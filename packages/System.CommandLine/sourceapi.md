# System.CommandLine 3.0.1

- Package: System.CommandLine 3.0.1, published 2026-12-08T17:56:56Z, framework folder net10.0 (of net10.0, netstandard2.0), SHA-256 3bf0cd979824002af03c9b81786cb67f1cb0d26360994e0db155910fd9438f62
- Source: https://api.nuget.org/v3-flatcontainer/system.commandline/3.0.1/system.commandline.3.0.1.nupkg
- Declared public and protected API, read from the assemblies' metadata. Types and members are in ordinal order.

## lib/net10.0/System.CommandLine.dll

Assembly System.CommandLine, Version=3.0.1.0, informational version 3.0.1+d203efbcc95e6e682202de9bfe890a1bfd20a3f9; 38 types.

### System.CommandLine.Argument

```text
abstract class System.CommandLine.Argument : System.CommandLine.Symbol
protected System.Void .ctor(System.String name)
public System.Object GetDefaultValue()
public virtual System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.CommandLine.Completions.CompletionContext context)
public virtual System.String ToString()
public System.Boolean CaptureRemainingTokens { get:public; set:public; }
public System.Collections.Generic.List`1<System.Action`1<System.CommandLine.Parsing.ArgumentResult>> Validators { get:public; }
public System.Collections.Generic.List`1<System.Func`2<System.CommandLine.Completions.CompletionContext, System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem>>> CompletionSources { get:public; }
public System.CommandLine.ArgumentArity Arity { get:public; set:public; }
public System.String HelpName { get:public; set:public; }
public abstract System.Boolean HasDefaultValue { get:public; }
public abstract System.Type ValueType { get:public; }
```

### System.CommandLine.ArgumentArity

```text
readonly struct System.CommandLine.ArgumentArity : System.IEquatable`1<System.CommandLine.ArgumentArity>
public System.Void .ctor(System.Int32 minimumNumberOfValues, System.Int32 maximumNumberOfValues)
public System.Boolean Equals(System.CommandLine.ArgumentArity other)
public virtual System.Boolean Equals(System.Object obj)
public virtual System.Int32 GetHashCode()
public System.Int32 MaximumNumberOfValues { get:public; }
public System.Int32 MinimumNumberOfValues { get:public; }
public static System.CommandLine.ArgumentArity ExactlyOne { get:public; }
public static System.CommandLine.ArgumentArity OneOrMore { get:public; }
public static System.CommandLine.ArgumentArity Zero { get:public; }
public static System.CommandLine.ArgumentArity ZeroOrMore { get:public; }
public static System.CommandLine.ArgumentArity ZeroOrOne { get:public; }
```

### System.CommandLine.ArgumentValidation

```text
static class System.CommandLine.ArgumentValidation
public static System.CommandLine.Argument`1<System.IO.DirectoryInfo> AcceptExistingOnly(this System.CommandLine.Argument`1<System.IO.DirectoryInfo> argument)
public static System.CommandLine.Argument`1<System.IO.FileInfo> AcceptExistingOnly(this System.CommandLine.Argument`1<System.IO.FileInfo> argument)
public static System.CommandLine.Argument`1<System.IO.FileSystemInfo> AcceptExistingOnly(this System.CommandLine.Argument`1<System.IO.FileSystemInfo> argument)
public static System.CommandLine.Argument`1<T> AcceptExistingOnly<T>(this System.CommandLine.Argument`1<T> argument) where T : System.Collections.Generic.IEnumerable`1<System.IO.FileSystemInfo>
public static System.CommandLine.Argument`1<T> AcceptLegalFileNamesOnly<T>(this System.CommandLine.Argument`1<T> argument)
public static System.CommandLine.Argument`1<T> AcceptLegalFilePathsOnly<T>(this System.CommandLine.Argument`1<T> argument)
public static System.CommandLine.Argument`1<T> AcceptOnlyFromAmong<T>(this System.CommandLine.Argument`1<T> argument, System.StringComparer comparer, System.String[] values)
public static System.CommandLine.Argument`1<T> AcceptOnlyFromAmong<T>(this System.CommandLine.Argument`1<T> argument, System.String[] values)
```

### System.CommandLine.Argument\`1

```text
class System.CommandLine.Argument`1<T> : System.CommandLine.Argument
public System.Void .ctor(System.String name)
public System.Func`2<System.CommandLine.Parsing.ArgumentResult, T> CustomParser { get:public; set:public; }
public System.Func`2<System.CommandLine.Parsing.ArgumentResult, T> DefaultValueFactory { get:public; set:public; }
public virtual System.Boolean HasDefaultValue { get:public; }
public virtual System.Type ValueType { get:public; }
```

### System.CommandLine.Command

```text
class System.CommandLine.Command : System.CommandLine.Symbol, System.Collections.IEnumerable
public System.Void .ctor(System.String name, System.String description = null)
public System.CommandLine.ParseResult Parse(System.Collections.Generic.IReadOnlyList`1<System.String> args, System.CommandLine.ParserConfiguration configuration = null)
public System.CommandLine.ParseResult Parse(System.String commandLine, System.CommandLine.ParserConfiguration configuration = null)
public System.Void Add(System.CommandLine.Argument argument)
public System.Void Add(System.CommandLine.Command command)
public System.Void Add(System.CommandLine.Option option)
public System.Void SetAction(System.Action`1<System.CommandLine.ParseResult> action)
public System.Void SetAction(System.Func`2<System.CommandLine.ParseResult, System.Int32> action)
public System.Void SetAction(System.Func`2<System.CommandLine.ParseResult, System.Threading.Tasks.Task> action)
public System.Void SetAction(System.Func`2<System.CommandLine.ParseResult, System.Threading.Tasks.Task`1<System.Int32>> action)
public System.Void SetAction(System.Func`3<System.CommandLine.ParseResult, System.Threading.CancellationToken, System.Threading.Tasks.Task> action)
public System.Void SetAction(System.Func`3<System.CommandLine.ParseResult, System.Threading.CancellationToken, System.Threading.Tasks.Task`1<System.Int32>> action)
public virtual System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.CommandLine.Completions.CompletionContext context)
public System.Boolean TreatUnmatchedTokensAsErrors { get:public; set:public; }
public System.Collections.Generic.ICollection`1<System.String> Aliases { get:public; }
public System.Collections.Generic.IEnumerable`1<System.CommandLine.Symbol> Children { get:public; }
public System.Collections.Generic.IList`1<System.CommandLine.Argument> Arguments { get:public; }
public System.Collections.Generic.IList`1<System.CommandLine.Command> Subcommands { get:public; }
public System.Collections.Generic.IList`1<System.CommandLine.Option> Options { get:public; }
public System.Collections.Generic.List`1<System.Action`1<System.CommandLine.Parsing.CommandResult>> Validators { get:public; }
public System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.CompletionSourceExtensions

```text
static class System.CommandLine.CompletionSourceExtensions
public static System.Void Add(this System.Collections.Generic.List`1<System.Func`2<System.CommandLine.Completions.CompletionContext, System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem>>> completionSources, System.Func`2<System.CommandLine.Completions.CompletionContext, System.Collections.Generic.IEnumerable`1<System.String>> completionsDelegate)
public static System.Void Add(this System.Collections.Generic.List`1<System.Func`2<System.CommandLine.Completions.CompletionContext, System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem>>> completionSources, System.String[] completions)
```

### System.CommandLine.Completions.CompletionContext

```text
class System.CommandLine.Completions.CompletionContext
protected static System.String GetWordToComplete(System.CommandLine.ParseResult parseResult, System.Nullable`1<System.Int32> position = null)
public System.CommandLine.ParseResult ParseResult { get:public; }
public System.String WordToComplete { get:public; }
public static System.CommandLine.Completions.CompletionContext Empty { get:public; }
```

### System.CommandLine.Completions.CompletionItem

```text
class System.CommandLine.Completions.CompletionItem : System.IEquatable`1<System.CommandLine.Completions.CompletionItem>
public System.Void .ctor(System.String label, System.String kind = "Value", System.String sortText = null, System.String insertText = null, System.String documentation = null, System.String detail = null)
public System.Boolean Equals(System.CommandLine.Completions.CompletionItem other)
public virtual System.Boolean Equals(System.Object obj)
public virtual System.Int32 GetHashCode()
public virtual System.String ToString()
public System.String Detail { get:public; }
public System.String Documentation { get:public; set:public; }
public System.String InsertText { get:public; }
public System.String Kind { get:public; }
public System.String Label { get:public; }
public System.String SortText { get:public; }
```

### System.CommandLine.Completions.SuggestDirective

```text
sealed class System.CommandLine.Completions.SuggestDirective : System.CommandLine.Directive
public System.Void .ctor()
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.Completions.TextCompletionContext

```text
class System.CommandLine.Completions.TextCompletionContext : System.CommandLine.Completions.CompletionContext
public System.CommandLine.Completions.TextCompletionContext AtCursorPosition(System.Int32 position)
public System.Int32 CursorPosition { get:public; }
public System.String CommandLineText { get:public; }
```

### System.CommandLine.DiagramDirective

```text
sealed class System.CommandLine.DiagramDirective : System.CommandLine.Directive
public System.Void .ctor()
public System.Int32 ParseErrorReturnValue { get:public; set:public; }
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.Directive

```text
class System.CommandLine.Directive : System.CommandLine.Symbol
public System.Void .ctor(System.String name)
public virtual System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.CommandLine.Completions.CompletionContext context)
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.EnvironmentVariablesDirective

```text
sealed class System.CommandLine.EnvironmentVariablesDirective : System.CommandLine.Directive
public System.Void .ctor()
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.Help.HelpAction

```text
sealed class System.CommandLine.Help.HelpAction : System.CommandLine.Invocation.SynchronousCommandLineAction
public System.Void .ctor()
public virtual System.Int32 Invoke(System.CommandLine.ParseResult parseResult)
public System.Int32 MaxWidth { get:public; set:public; }
public virtual System.Boolean ClearsParseErrors { get:public; }
```

### System.CommandLine.Help.HelpOption

```text
sealed class System.CommandLine.Help.HelpOption : System.CommandLine.Option
public System.Void .ctor()
public System.Void .ctor(System.String name, System.String[] aliases)
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
public virtual System.Type ValueType { get:public; }
```

### System.CommandLine.Invocation.AsynchronousCommandLineAction

```text
abstract class System.CommandLine.Invocation.AsynchronousCommandLineAction : System.CommandLine.Invocation.CommandLineAction
protected System.Void .ctor()
public abstract System.Threading.Tasks.Task`1<System.Int32> InvokeAsync(System.CommandLine.ParseResult parseResult, System.Threading.CancellationToken cancellationToken = null)
```

### System.CommandLine.Invocation.CommandLineAction

```text
abstract class System.CommandLine.Invocation.CommandLineAction
public virtual System.Boolean ClearsParseErrors { get:public; }
public virtual System.Boolean Terminating { get:public; }
```

### System.CommandLine.Invocation.ParseErrorAction

```text
sealed class System.CommandLine.Invocation.ParseErrorAction : System.CommandLine.Invocation.SynchronousCommandLineAction
public System.Void .ctor()
public virtual System.Int32 Invoke(System.CommandLine.ParseResult parseResult)
public System.Boolean ShowHelp { get:public; set:public; }
public System.Boolean ShowTypoCorrections { get:public; set:public; }
```

### System.CommandLine.Invocation.SynchronousCommandLineAction

```text
abstract class System.CommandLine.Invocation.SynchronousCommandLineAction : System.CommandLine.Invocation.CommandLineAction
protected System.Void .ctor()
public abstract System.Int32 Invoke(System.CommandLine.ParseResult parseResult)
```

### System.CommandLine.InvocationConfiguration

```text
class System.CommandLine.InvocationConfiguration
public System.Void .ctor()
public System.Boolean EnableDefaultExceptionHandler { get:public; set:public; }
public System.IO.TextWriter Error { get:public; set:public; }
public System.IO.TextWriter Output { get:public; set:public; }
public System.Nullable`1<System.TimeSpan> ProcessTerminationTimeout { get:public; set:public; }
```

### System.CommandLine.Option

```text
abstract class System.CommandLine.Option : System.CommandLine.Symbol
protected System.Void .ctor(System.String name, System.String[] aliases)
public System.Object GetDefaultValue()
public virtual System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.CommandLine.Completions.CompletionContext context)
public System.Boolean AllowMultipleArgumentsPerToken { get:public; set:public; }
public System.Boolean HasDefaultValue { get:public; }
public System.Boolean Recursive { get:public; set:public; }
public System.Boolean Required { get:public; set:public; }
public System.Collections.Generic.ICollection`1<System.String> Aliases { get:public; }
public System.Collections.Generic.List`1<System.Action`1<System.CommandLine.Parsing.OptionResult>> Validators { get:public; }
public System.Collections.Generic.List`1<System.Func`2<System.CommandLine.Completions.CompletionContext, System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem>>> CompletionSources { get:public; }
public System.CommandLine.ArgumentArity Arity { get:public; set:public; }
public System.String HelpName { get:public; set:public; }
public abstract System.Type ValueType { get:public; }
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
```

### System.CommandLine.OptionValidation

```text
static class System.CommandLine.OptionValidation
public static System.CommandLine.Option`1<System.IO.DirectoryInfo> AcceptExistingOnly(this System.CommandLine.Option`1<System.IO.DirectoryInfo> option)
public static System.CommandLine.Option`1<System.IO.FileInfo> AcceptExistingOnly(this System.CommandLine.Option`1<System.IO.FileInfo> option)
public static System.CommandLine.Option`1<System.IO.FileSystemInfo> AcceptExistingOnly(this System.CommandLine.Option`1<System.IO.FileSystemInfo> option)
public static System.CommandLine.Option`1<T> AcceptExistingOnly<T>(this System.CommandLine.Option`1<T> option) where T : System.Collections.Generic.IEnumerable`1<System.IO.FileSystemInfo>
```

### System.CommandLine.Option\`1

```text
class System.CommandLine.Option`1<T> : System.CommandLine.Option
public System.Void .ctor(System.String name, System.String[] aliases)
public System.CommandLine.Option`1<T> AcceptLegalFileNamesOnly()
public System.CommandLine.Option`1<T> AcceptLegalFilePathsOnly()
public System.CommandLine.Option`1<T> AcceptOnlyFromAmong(System.StringComparer comparer, System.String[] values)
public System.CommandLine.Option`1<T> AcceptOnlyFromAmong(System.String[] values)
public System.Func`2<System.CommandLine.Parsing.ArgumentResult, T> CustomParser { get:public; set:public; }
public System.Func`2<System.CommandLine.Parsing.ArgumentResult, T> DefaultValueFactory { get:public; set:public; }
public virtual System.Type ValueType { get:public; }
```

### System.CommandLine.ParseResult

```text
sealed class System.CommandLine.ParseResult
public System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.Nullable`1<System.Int32> position = null)
public System.CommandLine.Completions.CompletionContext GetCompletionContext()
public System.CommandLine.Parsing.ArgumentResult GetResult(System.CommandLine.Argument argument)
public System.CommandLine.Parsing.CommandResult GetResult(System.CommandLine.Command command)
public System.CommandLine.Parsing.DirectiveResult GetResult(System.CommandLine.Directive directive)
public System.CommandLine.Parsing.OptionResult GetResult(System.CommandLine.Option option)
public System.CommandLine.Parsing.SymbolResult GetResult(System.CommandLine.Symbol symbol)
public System.CommandLine.Parsing.SymbolResult GetResult(System.String name)
public System.Int32 Invoke(System.CommandLine.InvocationConfiguration configuration = null)
public System.Threading.Tasks.Task`1<System.Int32> InvokeAsync(System.CommandLine.InvocationConfiguration configuration = null, System.Threading.CancellationToken cancellationToken = null)
public T GetRequiredValue<T>(System.CommandLine.Argument`1<T> argument)
public T GetRequiredValue<T>(System.CommandLine.Option`1<T> option)
public T GetRequiredValue<T>(System.String name)
public T GetValue<T>(System.CommandLine.Argument`1<T> argument)
public T GetValue<T>(System.CommandLine.Option`1<T> option)
public T GetValue<T>(System.String name)
public virtual System.String ToString()
public System.Collections.Generic.IReadOnlyList`1<System.CommandLine.Parsing.ParseError> Errors { get:public; }
public System.Collections.Generic.IReadOnlyList`1<System.CommandLine.Parsing.Token> Tokens { get:public; }
public System.Collections.Generic.IReadOnlyList`1<System.String> UnmatchedTokens { get:public; }
public System.CommandLine.Invocation.CommandLineAction Action { get:public; }
public System.CommandLine.InvocationConfiguration InvocationConfiguration { get:public; }
public System.CommandLine.ParserConfiguration Configuration { get:public; }
public System.CommandLine.Parsing.CommandResult CommandResult { get:public; }
public System.CommandLine.Parsing.CommandResult RootCommandResult { get:public; }
```

### System.CommandLine.ParserConfiguration

```text
class System.CommandLine.ParserConfiguration
public System.Void .ctor()
public System.Boolean EnablePosixBundling { get:public; set:public; }
public System.CommandLine.Parsing.TryReplaceToken ResponseFileTokenReplacer { get:public; set:public; }
```

### System.CommandLine.Parsing.ArgumentResult

```text
sealed class System.CommandLine.Parsing.ArgumentResult : System.CommandLine.Parsing.SymbolResult
public System.Void OnlyTake(System.Int32 numberOfTokens)
public T GetValueOrDefault<T>()
public virtual System.String ToString()
public virtual System.Void AddError(System.String errorMessage)
public System.Boolean Implicit { get:public; }
public System.CommandLine.Argument Argument { get:public; }
```

### System.CommandLine.Parsing.CommandLineParser

```text
static class System.CommandLine.Parsing.CommandLineParser
public static System.Collections.Generic.IEnumerable`1<System.String> SplitCommandLine(System.String commandLine)
public static System.CommandLine.ParseResult Parse(System.CommandLine.Command command, System.Collections.Generic.IReadOnlyList`1<System.String> args, System.CommandLine.ParserConfiguration configuration = null)
public static System.CommandLine.ParseResult Parse(System.CommandLine.Command command, System.String commandLine, System.CommandLine.ParserConfiguration configuration = null)
```

### System.CommandLine.Parsing.CommandResult

```text
sealed class System.CommandLine.Parsing.CommandResult : System.CommandLine.Parsing.SymbolResult
public virtual System.String ToString()
public System.Collections.Generic.IEnumerable`1<System.CommandLine.Parsing.SymbolResult> Children { get:public; }
public System.CommandLine.Command Command { get:public; }
public System.CommandLine.Parsing.Token IdentifierToken { get:public; }
```

### System.CommandLine.Parsing.DirectiveResult

```text
sealed class System.CommandLine.Parsing.DirectiveResult : System.CommandLine.Parsing.SymbolResult
public System.Collections.Generic.IReadOnlyList`1<System.String> Values { get:public; }
public System.CommandLine.Directive Directive { get:public; }
public System.CommandLine.Parsing.Token Token { get:public; }
```

### System.CommandLine.Parsing.OptionResult

```text
sealed class System.CommandLine.Parsing.OptionResult : System.CommandLine.Parsing.SymbolResult
public T GetValueOrDefault<T>()
public virtual System.String ToString()
public System.Boolean Implicit { get:public; }
public System.CommandLine.Option Option { get:public; }
public System.CommandLine.Parsing.Token IdentifierToken { get:public; }
public System.Int32 IdentifierTokenCount { get:public; }
```

### System.CommandLine.Parsing.ParseError

```text
sealed class System.CommandLine.Parsing.ParseError
public virtual System.String ToString()
public System.CommandLine.Parsing.SymbolResult SymbolResult { get:public; }
public System.String Message { get:public; }
```

### System.CommandLine.Parsing.SymbolResult

```text
abstract class System.CommandLine.Parsing.SymbolResult
public System.CommandLine.Parsing.ArgumentResult GetResult(System.CommandLine.Argument argument)
public System.CommandLine.Parsing.CommandResult GetResult(System.CommandLine.Command command)
public System.CommandLine.Parsing.DirectiveResult GetResult(System.CommandLine.Directive directive)
public System.CommandLine.Parsing.OptionResult GetResult(System.CommandLine.Option option)
public System.CommandLine.Parsing.SymbolResult GetResult(System.String name)
public T GetRequiredValue<T>(System.CommandLine.Argument`1<T> argument)
public T GetRequiredValue<T>(System.CommandLine.Option`1<T> option)
public T GetRequiredValue<T>(System.String name)
public T GetValue<T>(System.CommandLine.Argument`1<T> argument)
public T GetValue<T>(System.CommandLine.Option`1<T> option)
public T GetValue<T>(System.String name)
public virtual System.Void AddError(System.String errorMessage)
public System.Collections.Generic.IEnumerable`1<System.CommandLine.Parsing.ParseError> Errors { get:public; }
public System.Collections.Generic.IReadOnlyList`1<System.CommandLine.Parsing.Token> Tokens { get:public; }
public System.CommandLine.Parsing.SymbolResult Parent { get:public; }
```

### System.CommandLine.Parsing.Token

```text
sealed class System.CommandLine.Parsing.Token : System.IEquatable`1<System.CommandLine.Parsing.Token>
public System.Void .ctor(System.String value, System.CommandLine.Parsing.TokenType type, System.CommandLine.Symbol symbol)
public System.Boolean Equals(System.CommandLine.Parsing.Token other)
public static System.Boolean op_Equality(System.CommandLine.Parsing.Token left, System.CommandLine.Parsing.Token right)
public static System.Boolean op_Inequality(System.CommandLine.Parsing.Token left, System.CommandLine.Parsing.Token right)
public virtual System.Boolean Equals(System.Object obj)
public virtual System.Int32 GetHashCode()
public virtual System.String ToString()
public System.CommandLine.Parsing.TokenType Type { get:public; }
public System.String Value { get:public; }
```

### System.CommandLine.Parsing.TokenType

```text
enum System.CommandLine.Parsing.TokenType
public System.Int32 value__
public static const System.CommandLine.Parsing.TokenType Argument = 0
public static const System.CommandLine.Parsing.TokenType Command = 1
public static const System.CommandLine.Parsing.TokenType Directive = 4
public static const System.CommandLine.Parsing.TokenType DoubleDash = 3
public static const System.CommandLine.Parsing.TokenType Option = 2
```

### System.CommandLine.Parsing.TryReplaceToken

```text
delegate System.CommandLine.Parsing.TryReplaceToken
public System.Void .ctor(System.Object object, System.IntPtr method)
public virtual System.Boolean EndInvoke(out System.Collections.Generic.IReadOnlyList`1<System.String> replacementTokens, out System.String errorMessage, System.IAsyncResult result)
public virtual System.Boolean Invoke(System.String tokenToReplace, out System.Collections.Generic.IReadOnlyList`1<System.String> replacementTokens, out System.String errorMessage)
public virtual System.IAsyncResult BeginInvoke(System.String tokenToReplace, out System.Collections.Generic.IReadOnlyList`1<System.String> replacementTokens, out System.String errorMessage, System.AsyncCallback callback, System.Object object)
```

### System.CommandLine.RootCommand

```text
class System.CommandLine.RootCommand : System.CommandLine.Command
public System.Void .ctor(System.String description = "")
public System.Void Add(System.CommandLine.Directive directive)
public System.Collections.Generic.IList`1<System.CommandLine.Directive> Directives { get:public; }
public System.String HelpName { get:public; set:public; }
public static System.String ExecutableName { get:public; }
public static System.String ExecutablePath { get:public; }
```

### System.CommandLine.Symbol

```text
abstract class System.CommandLine.Symbol
public abstract System.Collections.Generic.IEnumerable`1<System.CommandLine.Completions.CompletionItem> GetCompletions(System.CommandLine.Completions.CompletionContext context)
public virtual System.String ToString()
public System.Boolean Hidden { get:public; set:public; }
public System.Collections.Generic.IEnumerable`1<System.CommandLine.Symbol> Parents { get:public; }
public System.String Description { get:public; set:public; }
public System.String Name { get:public; }
```

### System.CommandLine.VersionOption

```text
sealed class System.CommandLine.VersionOption : System.CommandLine.Option
public System.Void .ctor()
public System.Void .ctor(System.String name, System.String[] aliases)
public virtual System.CommandLine.Invocation.CommandLineAction Action { get:public; set:public; }
public virtual System.Type ValueType { get:public; }
```
