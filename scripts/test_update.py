"""Tests for the arranging logic in update.py. No network and no RefTrace: python3 -m unittest discover -s scripts"""
import unittest
from unittest import mock

import update


def api(*types):
    return {"assemblies": [{"types": [{"name": name, "members": [{"name": member} for member in members]}
                                       for name, members in types]}]}


class Names(unittest.TestCase):
    def test_simple_name_drops_namespace_nesting_and_arity(self):
        self.assertEqual("Option", update.simple_name("System.CommandLine.Option`1"))
        self.assertEqual("Inner", update.simple_name("N.Outer`1+Inner`2"))
        self.assertEqual("Global", update.simple_name("Global"))

    def test_api_names_skip_constructors_operators_and_enum_storage(self):
        names = update.api_names(api(("A.B.Command", [".ctor", "Add", "op_Implicit"]), ("A.Kind", ["value__", "One"])))
        self.assertEqual({"Command", "Kind"}, names["types"])
        self.assertEqual({"Add", "One"}, names["members"])
        self.assertEqual({"A", "B"}, names["namespaces"])

    def test_retired_names_are_those_last_seen_in_an_older_version(self):
        last_seen = {}
        update.record_names(last_seen, update.api_names(api(("N.Old", ["SetHandler", "Count", "Keep"]))), "1.0.0")
        update.record_names(last_seen, update.api_names(api(("N.New", ["Keep"]))), "2.0.0")
        retired = update.retired_names(last_seen, "2.0.0", ambiguous={"Count"})
        self.assertEqual({"Old": "1.0.0"}, retired["types"])
        self.assertEqual({"SetHandler": "1.0.0"}, retired["members"])

    def test_ambiguous_names_cover_the_base_library_and_namespace_parts(self):
        current = update.api_names(api(("Pkg.Completions.Item", ["Label"])))
        base = update.api_names(api(("System.Console", ["WriteLine"])))
        self.assertEqual({"Console", "WriteLine", "System", "Pkg", "Completions"}, update.ambiguous_names(current, base))


class Changes(unittest.TestCase):
    COMPARISON = "\n".join([
        "# Pkg 1.0.0 to 2.0.0", "", "- Types: 0 added, 0 removed, 1 changed", "", "## Changed types", "",
        "### N.T\\`1", "", "```diff", "  class N.T`1<T>", "+ public System.Void M()", "# not a heading", "```"]) + "\n"

    def test_section_demotes_headings_but_not_code(self):
        section = update.change_section("Pkg", "2.0.0", "2026-11-10T13:09:04Z", "1.0.0", self.COMPARISON)
        lines = section.split("\n")
        self.assertEqual("## 2.0.0 (published 2026-11-10), since 1.0.0", lines[0])
        self.assertIn("### Changed types", lines)
        self.assertIn("#### N.T\\`1", lines)
        self.assertIn("# not a heading", lines)
        self.assertNotIn("# Pkg 1.0.0 to 2.0.0", lines)
        self.assertTrue(section.endswith("```\n"))

    def test_sections_round_trip_and_list_versions_newest_first(self):
        newest = update.change_section("Pkg", "2.0.0", "2026-11-10T13:09:04Z", "1.0.0", self.COMPARISON)
        first = update.first_section("1.0.0", None)
        text = update.changes_header("Pkg") + "\n" + "\n".join([newest, first])
        self.assertEqual(["2.0.0", "1.0.0"], update.tracked_versions(text))
        self.assertEqual([newest, first], update.split_sections(text))
        self.assertIn("publish date not recorded", first)


class Learn(unittest.TestCase):
    PAGE = "\n".join([
        "Use `Option<T>` and call `rootCommand.SetHandler(...)`. Version 2.0.0-beta5 changed this; see 9.0.0 and 10.0.",
        "```csharp", "var command = new RootCommand();", "command.SetAction(result => Console.WriteLine(result.Count));",
        "InvocationContext context;", "```", "Plain text mentions SetHandler2 and Legacy without code."])

    def test_page_facts_match_types_anywhere_and_members_only_after_a_dot(self):
        current = {"types": {"RootCommand", "Option"}, "members": {"SetAction", "Count", "RootCommand"}}
        retired = {"types": {"InvocationContext": "1.0.0", "Legacy": "1.0.0"}, "members": {"SetHandler": "1.0.0", "command": "1.0.0"}}
        facts = update.page_facts(self.PAGE, current, retired)
        self.assertEqual(["Option", "RootCommand"], facts["types"])
        self.assertEqual(["Count", "SetAction"], facts["members"])
        # Legacy stands outside code, and `command` is never accessed with a dot.
        self.assertEqual({"InvocationContext": "1.0.0", "SetHandler": "1.0.0"}, facts["retired"])
        self.assertEqual(["2.0.0-beta5", "9.0.0"], facts["versions"])

    def test_a_cut_answer_is_asked_for_again_and_then_refused(self):
        page = "# Page\n" + "text " * 400
        answers = iter(["", "Too many requests", page])
        with mock.patch.object(update, "learn_answer", side_effect=lambda url: next(answers)), \
                mock.patch.object(update.time, "sleep") as sleep:
            self.assertEqual(page, update.learn_text("https://learn.example/page", len(page)))
            self.assertEqual(2, sleep.call_count)
        with mock.patch.object(update, "learn_answer", return_value="Too many requests"), \
                mock.patch.object(update.time, "sleep"):
            with self.assertRaisesRegex(update.UpdateError, "nothing was written"):
                update.learn_text("https://learn.example/page", len(page))
        self.assertTrue(update.complete_answer("x" * 200, 10))
        self.assertFalse(update.complete_answer("x" * 199, 10))

    def test_document_is_stable_and_reports_age(self):
        page = {"url": "https://learn.example/page", "title": "Page", "updated": "2025-12-04T22:24:00.0000000Z",
                "ms_date": "", "commit": "", "commit_url": "", "age": "updated 340 days before it was published",
                "types": ["Option"], "members": [], "retired": {"SetHandler": "1.0.0"}, "versions": []}
        document = update.learn_document("Pkg", "2.0.0", "2026-11-10T13:09:04Z", [page])
        self.assertEqual(document, update.learn_document("Pkg", "2.0.0", "2026-11-10T13:09:04Z", [page]))
        self.assertIn("| [Page](https://learn.example/page) | 2025-12-04 | updated 340 days before it was published | 1 |", document)
        self.assertIn("- Names in its code that this version no longer has: `SetHandler` (last in 1.0.0)", document)
        self.assertEqual(340, update.days_between("2025-12-04T22:24:00.0000000Z", "2026-11-10T13:09:04Z"))

    def test_document_renders_commit_without_url_as_inline_code(self):
        page = {"url": "https://learn.example/page", "title": "Page", "updated": "2025-12-04T22:24:00Z",
                "ms_date": "", "commit": "abcdef1234567890", "commit_url": "", "age": "not known",
                "types": [], "members": [], "retired": {}, "versions": []}
        document = update.learn_document("Pkg", "2.0.0", None, [page])
        self.assertIn("source commit `abcdef1234`", document)
        self.assertNotIn("]()", document)


class Hardening(unittest.TestCase):
    def test_build_version_chain_preserves_previously_tracked_versions_and_deduplicates(self):
        chain = update.build_version_chain(
            ["2.0.0-beta4", "2.0.0"],
            ["3.0.1", "3.0.0", "2.0.0", "2.0.0-beta4"],
            "3.0.1",
        )
        self.assertEqual(["2.0.0-beta4", "2.0.0", "3.0.0", "3.0.1"], chain)
        self.assertEqual(["1.0.0", "2.0.0"], update.build_version_chain(["1.0.0", "2.0.0"], [], "2.0.0"))

    def test_ref_command_handles_empty_env_and_expands_tilde(self):
        with mock.patch.dict(update.os.environ, {"REF": "   "}):
            self.assertEqual(["dotnet", "tool", "run", "ref", "--"], update.ref_command())
        with mock.patch.dict(update.os.environ, {"REF": "~/bin/ref --flag"}):
            cmd = update.ref_command()
            self.assertFalse(cmd[0].startswith("~"))
            self.assertTrue(cmd[0].endswith("/bin/ref"))
            self.assertEqual("--flag", cmd[1])

    def test_ref_json_rejects_nonzero_exit_and_non_dict(self):
        bad_exit = mock.Mock(returncode=1, stdout='{"data": {}}', stderr="boom")
        with mock.patch.object(update.subprocess, "run", return_value=bad_exit):
            with self.assertRaisesRegex(update.UpdateError, "failed \\(1\\)"):
                update.ref_json("api", "Pkg")
        non_dict = mock.Mock(returncode=0, stdout="[]", stderr="")
        with mock.patch.object(update.subprocess, "run", return_value=non_dict):
            with self.assertRaisesRegex(update.UpdateError, "non-object JSON"):
                update.ref_json("api", "Pkg")

    def test_http_retries_connection_reset_and_rejects_bad_utf8(self):
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = b"ok"
        with mock.patch.object(update.urllib.request, "urlopen", side_effect=[ConnectionResetError("reset"), response]), \
                mock.patch.object(update.time, "sleep") as sleep:
            self.assertEqual("ok", update.http("https://example.test", headers={}))
            self.assertEqual(1, sleep.call_count)

        bad_utf8 = mock.MagicMock()
        bad_utf8.__enter__.return_value.read.return_value = b"\xff\xfe"
        with mock.patch.object(update.urllib.request, "urlopen", return_value=bad_utf8):
            with self.assertRaisesRegex(update.UpdateError, "non-UTF-8"):
                update.http("https://example.test", headers={})

    def test_update_package_writes_nothing_if_learn_fetch_fails_and_supports_skip_learn(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            entry = {"id": "Demo.Pkg", "history": ["1.0.0"], "learn": ["https://learn.example/p"]}
            fake_api = lambda version: {
                "package": {"version": version, "published": "2026-12-01T00:00:00Z"},
                "assemblies": [{"types": [{"name": "Demo.Type", "members": [{"name": "Run"}]}]}],
            }
            with mock.patch.object(update, "ROOT", root), \
                    mock.patch.object(update, "ref_json", side_effect=lambda *args: fake_api(args[2] if len(args) > 2 else "2.0.0")), \
                    mock.patch.object(update, "ref", return_value="# Demo.Pkg\n\n## API\n"), \
                    mock.patch.object(update, "base_library_names", return_value={"types": set(), "members": set(), "namespaces": set()}), \
                    mock.patch.object(update, "read_learn_page", side_effect=update.UpdateError("Learn down")):
                with self.assertRaisesRegex(update.UpdateError, "Learn down"):
                    update.update_package(entry, rebuild=False)
                self.assertFalse((root / "packages" / "Demo.Pkg" / "CHANGES.md").exists())

                summary = update.update_package(entry, rebuild=False, skip_learn=True)
                self.assertEqual(["Demo.Pkg: tracked from 1.0.0 to 2.0.0"], summary)
                self.assertTrue((root / "packages" / "Demo.Pkg" / "CHANGES.md").exists())
                self.assertTrue((root / "packages" / "Demo.Pkg" / "names.json").exists())
                self.assertTrue((root / "packages" / "Demo.Pkg" / "sourceapi.md").exists())
                self.assertFalse((root / "packages" / "Demo.Pkg" / "microsoftlearnmcpdocumentation.md").exists())


class LostNames(unittest.TestCase):
    def test_a_rebuild_may_add_names_but_not_lose_them(self):
        import json, tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            before, after = Path(directory, "before"), Path(directory, "after")
            for root, names in ((before, {"types": {"Kept": "1.0", "Gone": "1.0"}, "members": {"Run": "1.0"}}),
                                (after, {"types": {"Kept": "2.0", "Added": "2.0"}, "members": {"Run": "2.0"}})):
                (root / "P").mkdir(parents=True)
                (root / "P" / "names.json").write_text(json.dumps(names))
            (before / "Q").mkdir()
            (before / "Q" / "names.json").write_text(json.dumps({"types": {"T": "1.0"}, "members": {}}))
            self.assertEqual(["P: type Gone", "Q: type T"], update.lost_names(before, after))
            self.assertEqual([], update.lost_names(after, after))


if __name__ == "__main__":
    unittest.main()
