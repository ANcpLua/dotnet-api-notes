# MSTest.TestFramework 4.5.3

- Package: MSTest.TestFramework 4.5.3, published 2026-11-11T15:28:16Z, framework folder net9.0 (of net9.0, net8.0, netstandard2.0, net462, uap10.0), SHA-256 6ee43da347a0cbefc39a53ce85c16b6e2e8fd4c6d9477020568e6dfcfb502b20
- Source: https://api.nuget.org/v3-flatcontainer/mstest.testframework/4.5.3/mstest.testframework.4.5.3.nupkg
- Declared public and protected API, read from the assemblies' metadata. Types and members are in ordinal order.

## buildTransitive/net9.0/MSTest.TestFramework.Extensions.dll

Assembly MSTest.TestFramework.Extensions, Version=4.5.3.0, informational version 4.5.3+0b1d8b5f7b2186835e2cf26292f3478f7cca087e; 6 types. Referenced through buildTransitive/net9.0/MSTest.TestFramework.targets; a condition there can select another copy.

### Microsoft.VisualStudio.TestTools.UnitTesting.DeploymentItemAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.DeploymentItemAttribute : System.Attribute
public System.Void .ctor(System.String path)
public System.Void .ctor(System.String path, System.String outputDirectory)
public System.String OutputDirectory { get:public; }
public System.String Path { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestRunInfo

```text
[experimental MSTESTEXP] interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestRunInfo
[experimental MSTESTEXP] public abstract System.Collections.Generic.IReadOnlyCollection`1<Microsoft.VisualStudio.TestTools.UnitTesting.PlannedTest> PlannedTests { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel Error = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel Informational = 0
public static const Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel Warning = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.PlannedTest

```text
[experimental MSTESTEXP] sealed class Microsoft.VisualStudio.TestTools.UnitTesting.PlannedTest
[experimental MSTESTEXP] public System.Void .ctor(System.String fullyQualifiedTestClassName, System.String testName, System.String testDisplayName, System.String assemblyPath, System.String managedTypeName, System.String managedMethodName, System.String declaringFilePath, System.Nullable`1<System.Int32> declaringLineNumber, System.Collections.Generic.IReadOnlyCollection`1<System.String> testCategories, System.Collections.Generic.IReadOnlyCollection`1<System.Collections.Generic.KeyValuePair`2<System.String, System.String>> testProperties)
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyCollection`1<System.Collections.Generic.KeyValuePair`2<System.String, System.String>> TestProperties { get:public; }
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyCollection`1<System.String> TestCategories { get:public; }
[experimental MSTESTEXP] public System.Nullable`1<System.Int32> DeclaringLineNumber { get:public; }
[experimental MSTESTEXP] public System.String AssemblyPath { get:public; }
[experimental MSTESTEXP] public System.String DeclaringFilePath { get:public; }
[experimental MSTESTEXP] public System.String FullyQualifiedTestClassName { get:public; }
[experimental MSTESTEXP] public System.String ManagedMethodName { get:public; }
[experimental MSTESTEXP] public System.String ManagedTypeName { get:public; }
[experimental MSTESTEXP] public System.String TestDisplayName { get:public; }
[experimental MSTESTEXP] public System.String TestName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestContext

```text
abstract class Microsoft.VisualStudio.TestTools.UnitTesting.TestContext
protected System.Void .ctor()
public abstract System.Void AddResultFile(System.String fileName)
public abstract System.Void DisplayMessage(Microsoft.VisualStudio.TestTools.UnitTesting.MessageLevel messageLevel, System.String message)
public abstract System.Void Write(System.String format, System.Object[] args)
public abstract System.Void Write(System.String message)
public abstract System.Void WriteLine(System.String format, System.Object[] args)
public abstract System.Void WriteLine(System.String message)
public System.Exception TestException { get:public; set:protected; }
public System.Int32 TestRunCount { get:public; }
public System.Object[] TestData { get:public; set:protected; }
public System.String TestDisplayName { get:public; set:protected; }
public System.Threading.CancellationToken CancellationToken { get:public; }
public abstract System.Collections.Generic.IDictionary`2<System.String, System.Object> Properties { get:public; }
[experimental MSTESTEXP] public static Microsoft.VisualStudio.TestTools.UnitTesting.TestContext Current { get:public; }
public virtual Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome CurrentTestOutcome { get:public; }
public virtual System.String DeploymentDirectory { get:public; }
public virtual System.String FullyQualifiedTestClassName { get:public; }
public virtual System.String ResultsDirectory { get:public; }
public virtual System.String TestName { get:public; }
public virtual System.String TestResultsDirectory { get:public; }
public virtual System.String TestRunDirectory { get:public; }
public virtual System.String TestRunResultsDirectory { get:public; }
public virtual System.String TestTempDirectory { get:public; }
public virtual System.Threading.CancellationTokenSource CancellationTokenSource { get:public; set:protected-internal; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestRun

```text
[experimental MSTESTEXP] static class Microsoft.VisualStudio.TestTools.UnitTesting.TestRun
[experimental MSTESTEXP] public static Microsoft.VisualStudio.TestTools.UnitTesting.ITestRunInfo Current { get:public; }
```

## lib/net9.0/MSTest.TestFramework.dll

Assembly MSTest.TestFramework, Version=4.5.3.0, informational version 4.5.3+0b1d8b5f7b2186835e2cf26292f3478f7cca087e; 110 types.

### Microsoft.VisualStudio.TestTools.UnitTesting.ArchitectureConditionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.ArchitectureConditionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures architectures)
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures architectures)
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyCleanupAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyCleanupAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyFixtureProviderAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyFixtureProviderAttribute : System.Attribute
public System.Void .ctor(System.Type fixtureType)
public System.Type FixtureType { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyInitializeAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.AssemblyInitializeAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.Assert
[obsolete error: Assert.Equals should not be used for Assertions. Please use Assert.AreEqual & overloads instead.] public static System.Boolean Equals(System.Object objA, System.Object objB)
[obsolete error: Assert.ReferenceEquals should not be used for Assertions. Please use Assert.AreSame & overloads instead.] public static System.Boolean ReferenceEquals(System.Object objA, System.Object objB)
[experimental MSTESTEXP] public static System.IDisposable AddValueFormatter(System.Func`2<System.Func`2<System.Object, System.String>, System.Func`2<System.Object, System.String>> factory)
[experimental MSTESTEXP] public static System.IDisposable AddValueFormatter<T>(System.Func`2<T, System.String> formatter)
[experimental MSTESTEXP] public static System.IDisposable Scope()
public static System.Object ContainsSingle(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Object ContainsSingle(System.Func`2<System.Object, System.Boolean> predicate, System.Collections.IEnumerable collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Threading.Tasks.Task`1<TException> ThrowsAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static System.Threading.Tasks.Task`1<TException> ThrowsAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static System.Threading.Tasks.Task`1<TException> ThrowsAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsAsyncInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static System.Threading.Tasks.Task`1<TException> ThrowsExactlyAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static System.Threading.Tasks.Task`1<TException> ThrowsExactlyAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static System.Threading.Tasks.Task`1<TException> ThrowsExactlyAsync<TException>(System.Func`1<System.Threading.Tasks.Task> action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyAsyncInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static System.Void AreAllDistinct(System.Collections.IEnumerable collection, System.Collections.IEqualityComparer comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T, TCollection>(TCollection collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void AreAllDistinct<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.Memory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.ReadOnlyMemory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.ReadOnlySpan`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.Span`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(T[] collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllDistinct<T>(T[] collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllNotNull<T>(T[] collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType(System.Type expectedType, System.Collections.IEnumerable collection, System.String message = "", System.String expectedTypeExpression = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TExpected, TItem>(System.Memory`1<TItem> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TExpected, TItem>(System.ReadOnlyMemory`1<TItem> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TExpected, TItem>(System.ReadOnlySpan`1<TItem> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TExpected, TItem>(System.Span`1<TItem> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TExpected>(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TItem>(System.Type expectedType, System.Memory`1<TItem> collection, System.String message = "", System.String expectedTypeExpression = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TItem>(System.Type expectedType, System.ReadOnlyMemory`1<TItem> collection, System.String message = "", System.String expectedTypeExpression = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TItem>(System.Type expectedType, System.ReadOnlySpan`1<TItem> collection, System.String message = "", System.String expectedTypeExpression = "", System.String collectionExpression = "")
public static System.Void AreAllOfType<TItem>(System.Type expectedType, System.Span`1<TItem> collection, System.String message = "", System.String expectedTypeExpression = "", System.String collectionExpression = "")
public static System.Void AreEqual(System.Decimal expected, System.Decimal actual, System.Decimal delta, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Decimal expected, System.Decimal actual, System.Decimal delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Double expected, System.Double actual, System.Double delta, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Double expected, System.Double actual, System.Double delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Int64 expected, System.Int64 actual, System.Int64 delta, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Int64 expected, System.Int64 actual, System.Int64 delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Single expected, System.Single actual, System.Single delta, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.Single expected, System.Single actual, System.Single delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.String expected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.String expected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.String expected, System.String actual, System.Boolean ignoreCase, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual(System.String expected, System.String actual, System.Boolean ignoreCase, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual<T>(T expected, T actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual<T>(T expected, T actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreEqualInterpolatedStringHandler`1<T> message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual<T>(T expected, T actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEqual<T>(T expected, T actual, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreEqualInterpolatedStringHandler`1<T> message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, System.Boolean strict, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, System.Boolean strict, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, System.Boolean strict, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.Span`1<T> expected, System.Span`1<T> actual, System.Boolean strict, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(System.Span`1<T> expected, System.Span`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(T expected, T actual, System.Boolean strict, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreEquivalent<T>(T expected, T actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Decimal notExpected, System.Decimal actual, System.Decimal delta, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Decimal notExpected, System.Decimal actual, System.Decimal delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Double notExpected, System.Double actual, System.Double delta, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Double notExpected, System.Double actual, System.Double delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Int64 notExpected, System.Int64 actual, System.Int64 delta, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Int64 notExpected, System.Int64 actual, System.Int64 delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Single notExpected, System.Single actual, System.Single delta, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.Single notExpected, System.Single actual, System.Single delta, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.String notExpected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.String notExpected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.String notExpected, System.String actual, System.Boolean ignoreCase, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual(System.String notExpected, System.String actual, System.Boolean ignoreCase, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual<T>(T notExpected, T actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual<T>(T notExpected, T actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotEqualInterpolatedStringHandler`1<T> message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual<T>(T notExpected, T actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEqual<T>(T notExpected, T actual, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotEqualInterpolatedStringHandler`1<T> message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, System.Boolean strict, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, System.Boolean strict, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, System.Boolean strict, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, System.Boolean strict, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(T notExpected, T actual, System.Boolean strict, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotEquivalent<T>(T notExpected, T actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSame<T>(T notExpected, T actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSame<T>(T notExpected, T actual, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotSameInterpolatedStringHandler`1<T> message, System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable actual, System.Collections.IEqualityComparer comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable actual, System.Collections.IEqualityComparer comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T, TNotExpectedCollection, TActualCollection>(TNotExpectedCollection notExpected, TActualCollection actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "") where TNotExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TActualCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void AreNotSequenceEqual<T, TNotExpectedCollection, TActualCollection>(TNotExpectedCollection notExpected, TActualCollection actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "") where TNotExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TActualCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void AreNotSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Memory`1<T> notExpected, System.Memory`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(System.Span`1<T> notExpected, System.Span`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, System.Collections.Generic.IEnumerable`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, T[] actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, T[] actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, T[] actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreNotSequenceEqual<T>(T[] notExpected, T[] actual, System.String message = "", System.String notExpectedExpression = "", System.String actualExpression = "")
public static System.Void AreSame<T>(T expected, T actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSame<T>(T expected, T actual, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreSameInterpolatedStringHandler`1<T> message, System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual(System.Collections.IEnumerable expected, System.Collections.IEnumerable actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual(System.Collections.IEnumerable expected, System.Collections.IEnumerable actual, System.Collections.IEqualityComparer comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual(System.Collections.IEnumerable expected, System.Collections.IEnumerable actual, System.Collections.IEqualityComparer comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual(System.Collections.IEnumerable expected, System.Collections.IEnumerable actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T, TExpectedCollection, TActualCollection>(TExpectedCollection expected, TActualCollection actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "") where TExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TActualCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void AreSequenceEqual<T, TExpectedCollection, TActualCollection>(TExpectedCollection expected, TActualCollection actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "") where TExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TActualCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void AreSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Memory`1<T> expected, System.Memory`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Span`1<T> expected, System.Span`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Span`1<T> expected, System.Span`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Span`1<T> expected, System.Span`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(System.Span`1<T> expected, System.Span`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, System.Collections.Generic.IEnumerable`1<T> actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, System.Collections.Generic.IEnumerable`1<T> actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, T[] actual, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, T[] actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder order, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, T[] actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void AreSequenceEqual<T>(T[] expected, T[] actual, System.String message = "", System.String expectedExpression = "", System.String actualExpression = "")
public static System.Void Contains(System.Func`2<System.Object, System.Boolean> predicate, System.Collections.IEnumerable collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains(System.Object expected, System.Collections.IEnumerable collection, System.Collections.IEqualityComparer comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains(System.Object expected, System.Collections.IEnumerable collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains(System.String substring, System.String value, System.String message = "", System.String substringExpression = "", System.String valueExpression = "")
public static System.Void Contains(System.String substring, System.String value, System.StringComparison comparisonType, System.String message = "", System.String substringExpression = "", System.String valueExpression = "")
public static System.Void Contains<T, TCollection>(System.Func`2<T, System.Boolean> predicate, TCollection collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void Contains<T, TCollection>(T expected, TCollection collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void Contains<T, TCollection>(T expected, TCollection collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, System.Memory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, System.Span`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(System.Func`2<T, System.Boolean> predicate, T[] collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Collections.Generic.IEnumerable`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Memory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Memory`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.ReadOnlyMemory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.ReadOnlySpan`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Span`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, System.Span`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, T[] collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void Contains<T>(T expected, T[] collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll(System.Collections.IEnumerable expected, System.Collections.IEnumerable collection, System.Collections.IEqualityComparer comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll(System.Collections.IEnumerable expected, System.Collections.IEnumerable collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T, TExpectedCollection, TCollection>(TExpectedCollection expected, TCollection collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "") where TExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void ContainsAll<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.Memory`1<T> expected, System.Memory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.Memory`1<T> expected, System.Memory`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.ReadOnlyMemory`1<T> expected, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.ReadOnlySpan`1<T> expected, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.Span`1<T> expected, System.Span`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(System.Span`1<T> expected, System.Span`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(T[] expected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(T[] expected, T[] collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void ContainsAll<T>(T[] expected, T[] collection, System.String message = "", System.String expectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain(System.Func`2<System.Object, System.Boolean> predicate, System.Collections.IEnumerable collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain(System.Object notExpected, System.Collections.IEnumerable collection, System.Collections.IEqualityComparer comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain(System.Object notExpected, System.Collections.IEnumerable collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain(System.String substring, System.String value, System.String message = "", System.String substringExpression = "", System.String valueExpression = "")
public static System.Void DoesNotContain(System.String substring, System.String value, System.StringComparison comparisonType, System.String message = "", System.String substringExpression = "", System.String valueExpression = "")
public static System.Void DoesNotContain<T, TCollection>(System.Func`2<T, System.Boolean> predicate, TCollection collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void DoesNotContain<T, TCollection>(T notExpected, TCollection collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void DoesNotContain<T, TCollection>(T notExpected, TCollection collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, System.Memory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, System.Span`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(System.Func`2<T, System.Boolean> predicate, T[] collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Collections.Generic.IEnumerable`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Memory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Memory`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.ReadOnlyMemory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.ReadOnlySpan`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Span`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, System.Span`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, T[] collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContain<T>(T notExpected, T[] collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable collection, System.Collections.IEqualityComparer comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll(System.Collections.IEnumerable notExpected, System.Collections.IEnumerable collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T, TNotExpectedCollection, TCollection>(TNotExpectedCollection notExpected, TCollection collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "") where TNotExpectedCollection : System.Collections.Generic.IEnumerable`1<T> where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static System.Void DoesNotContainAll<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.Memory`1<T> notExpected, System.Memory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.Memory`1<T> notExpected, System.Memory`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.ReadOnlyMemory`1<T> notExpected, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.ReadOnlySpan`1<T> notExpected, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.Span`1<T> notExpected, System.Span`1<T> collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(System.Span`1<T> notExpected, System.Span`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(T[] notExpected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(T[] notExpected, T[] collection, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotContainAll<T>(T[] notExpected, T[] collection, System.String message = "", System.String notExpectedExpression = "", System.String collectionExpression = "")
public static System.Void DoesNotEndWith(System.String notExpectedSuffix, System.String value, System.String message = "", System.String notExpectedSuffixExpression = "", System.String valueExpression = "")
public static System.Void DoesNotEndWith(System.String notExpectedSuffix, System.String value, System.StringComparison comparisonType, System.String message = "", System.String notExpectedSuffixExpression = "", System.String valueExpression = "")
public static System.Void DoesNotMatchRegex(System.String pattern, System.String value, System.String message = "", System.String patternExpression = "", System.String valueExpression = "")
public static System.Void DoesNotMatchRegex(System.Text.RegularExpressions.Regex pattern, System.String value, System.String message = "", System.String patternExpression = "", System.String valueExpression = "")
public static System.Void DoesNotStartWith(System.String notExpectedPrefix, System.String value, System.String message = "", System.String notExpectedPrefixExpression = "", System.String valueExpression = "")
public static System.Void DoesNotStartWith(System.String notExpectedPrefix, System.String value, System.StringComparison comparisonType, System.String message = "", System.String notExpectedPrefixExpression = "", System.String valueExpression = "")
public static System.Void EndsWith(System.String expectedSuffix, System.String value, System.String message = "", System.String expectedSuffixExpression = "", System.String valueExpression = "")
public static System.Void EndsWith(System.String expectedSuffix, System.String value, System.StringComparison comparisonType, System.String message = "", System.String expectedSuffixExpression = "", System.String valueExpression = "")
public static System.Void Fail(System.String message = "")
public static System.Void HasCount(System.Int32 expected, System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Collections.Generic.IEnumerable`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Memory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.ReadOnlyMemory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.ReadOnlySpan`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, System.Span`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, T[] collection, System.String message = "", System.String collectionExpression = "")
public static System.Void HasCount<T>(System.Int32 expected, T[] collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void Inconclusive(System.String message = "")
public static System.Void IsEmpty(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Collections.Generic.IEnumerable`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Memory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.ReadOnlyMemory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.ReadOnlySpan`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(System.Span`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsEmpty<T>(T[] collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsEmpty<T>(T[] collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsExactInstanceOfType(System.Object value, System.Type expectedType, System.String message = "", System.String valueExpression = "")
public static System.Void IsExactInstanceOfType(System.Object value, System.Type expectedType, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsExactInstanceOfTypeInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsFalse(System.Nullable`1<System.Boolean> condition, System.String message = "", System.String conditionExpression = "")
public static System.Void IsFalse(System.Nullable`1<System.Boolean> condition, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsFalseInterpolatedStringHandler message, System.String conditionExpression = "")
public static System.Void IsGreaterThan<T>(T lowerBound, T value, System.String message = "", System.String lowerBoundExpression = "", System.String valueExpression = "") where T : System.IComparable`1<T>
public static System.Void IsGreaterThanOrEqualTo<T>(T lowerBound, T value, System.String message = "", System.String lowerBoundExpression = "", System.String valueExpression = "") where T : System.IComparable`1<T>
public static System.Void IsInRange<T>(T minValue, T maxValue, T value, System.String message = "", System.String minValueExpression = "", System.String maxValueExpression = "", System.String valueExpression = "") where T : struct, System.IComparable`1<T>, System.ValueType, new()
public static System.Void IsInstanceOfType(System.Object value, System.Type expectedType, System.String message = "", System.String valueExpression = "")
public static System.Void IsInstanceOfType(System.Object value, System.Type expectedType, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsInstanceOfTypeInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsLessThan<T>(T upperBound, T value, System.String message = "", System.String upperBoundExpression = "", System.String valueExpression = "") where T : System.IComparable`1<T>
public static System.Void IsLessThanOrEqualTo<T>(T upperBound, T value, System.String message = "", System.String upperBoundExpression = "", System.String valueExpression = "") where T : System.IComparable`1<T>
public static System.Void IsNegative<T>(T value, System.String message = "", System.String valueExpression = "") where T : struct, System.IComparable`1<T>, System.ValueType, new()
public static System.Void IsNotEmpty(System.Collections.IEnumerable collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Collections.Generic.IEnumerable`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Memory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.ReadOnlyMemory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.ReadOnlySpan`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(System.Span`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(T[] collection, System.String message = "", System.String collectionExpression = "")
public static System.Void IsNotEmpty<T>(T[] collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static System.Void IsNotExactInstanceOfType(System.Object value, System.Type wrongType, System.String message = "", System.String valueExpression = "")
public static System.Void IsNotExactInstanceOfType(System.Object value, System.Type wrongType, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotExactInstanceOfTypeInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsNotExactInstanceOfType<T>(System.Object value, System.String message = "", System.String valueExpression = "")
public static System.Void IsNotExactInstanceOfType<T>(System.Object value, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotExactInstanceOfTypeInterpolatedStringHandler`1<T> message, System.String valueExpression = "")
public static System.Void IsNotInstanceOfType(System.Object value, System.Type wrongType, System.String message = "", System.String valueExpression = "")
public static System.Void IsNotInstanceOfType(System.Object value, System.Type wrongType, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotInstanceOfTypeInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsNotInstanceOfType<T>(System.Object value, Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotInstanceOfTypeInterpolatedStringHandler`1<T> message, System.String valueExpression = "")
public static System.Void IsNotInstanceOfType<T>(System.Object value, System.String message = "", System.String valueExpression = "")
public static System.Void IsNotNull(System.Object value, System.String message = "", System.String valueExpression = "")
public static System.Void IsNotNull(System.Object value, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotNullInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsNull(System.Object value, System.String message = "", System.String valueExpression = "")
public static System.Void IsNull(System.Object value, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNullInterpolatedStringHandler message, System.String valueExpression = "")
public static System.Void IsPositive<T>(T value, System.String message = "", System.String valueExpression = "") where T : struct, System.IComparable`1<T>, System.ValueType, new()
public static System.Void IsTrue(System.Nullable`1<System.Boolean> condition, System.String message = "", System.String conditionExpression = "")
public static System.Void IsTrue(System.Nullable`1<System.Boolean> condition, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsTrueInterpolatedStringHandler message, System.String conditionExpression = "")
public static System.Void MatchesRegex(System.String pattern, System.String value, System.String message = "", System.String patternExpression = "", System.String valueExpression = "")
public static System.Void MatchesRegex(System.Text.RegularExpressions.Regex pattern, System.String value, System.String message = "", System.String patternExpression = "", System.String valueExpression = "")
public static System.Void StartsWith(System.String expectedPrefix, System.String value, System.String message = "", System.String expectedPrefixExpression = "", System.String valueExpression = "")
public static System.Void StartsWith(System.String expectedPrefix, System.String value, System.StringComparison comparisonType, System.String message = "", System.String expectedPrefixExpression = "", System.String valueExpression = "")
public static T ContainsSingle<T, TCollection>(System.Func`2<T, System.Boolean> predicate, TCollection collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "") where TCollection : System.Collections.Generic.IEnumerable`1<T>
public static T ContainsSingle<T>(System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Collections.Generic.IEnumerable`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, System.Collections.Generic.IEnumerable`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, System.Memory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, System.ReadOnlySpan`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, System.Span`1<T> collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Func`2<T, System.Boolean> predicate, T[] collection, System.String message = "", System.String predicateExpression = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Memory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Memory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T ContainsSingle<T>(System.ReadOnlyMemory`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.ReadOnlyMemory`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T ContainsSingle<T>(System.ReadOnlySpan`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.ReadOnlySpan`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Span`1<T> collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(System.Span`1<T> collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T ContainsSingle<T>(T[] collection, System.String message = "", System.String collectionExpression = "")
public static T ContainsSingle<T>(T[] collection, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<T> message, System.String collectionExpression = "")
public static T IsExactInstanceOfType<T>(System.Object value, System.String message = "", System.String valueExpression = "")
public static T IsExactInstanceOfType<T>(System.Object value, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsExactInstanceOfTypeInterpolatedStringHandler`1<T> message, System.String valueExpression = "")
public static T IsInstanceOfType<T>(System.Object value, System.String message = "", System.String valueExpression = "")
public static T IsInstanceOfType<T>(System.Object value, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsInstanceOfTypeInterpolatedStringHandler`1<T> message, System.String valueExpression = "")
public static TException Throws<TException>(System.Action action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static TException Throws<TException>(System.Action action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static TException Throws<TException>(System.Action action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static TException Throws<TException>(System.Func`1<System.Object> action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static TException Throws<TException>(System.Func`1<System.Object> action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static TException Throws<TException>(System.Func`1<System.Object> action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Action action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Action action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Action action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Func`1<System.Object> action, System.Func`2<System.Exception, System.String> messageBuilder, System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Func`1<System.Object> action, System.String message = "", System.String actionExpression = "") where TException : System.Exception
public static TException ThrowsExactly<TException>(System.Func`1<System.Object> action, ref Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyInterpolatedStringHandler`1<TException> message, System.String actionExpression = "") where TException : System.Exception
public static Microsoft.VisualStudio.TestTools.UnitTesting.Assert That { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreEqualInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreEqualInterpolatedStringHandler`1<TArgument>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument expected, TArgument actual, System.Collections.Generic.IEqualityComparer`1<TArgument> comparer, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument expected, TArgument actual, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotEqualInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotEqualInterpolatedStringHandler`1<TArgument>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument notExpected, TArgument actual, System.Collections.Generic.IEqualityComparer`1<TArgument> comparer, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument notExpected, TArgument actual, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotSameInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreNotSameInterpolatedStringHandler`1<TArgument>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument notExpected, TArgument actual, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreSameInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertAreSameInterpolatedStringHandler`1<TArgument>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TArgument expected, TArgument actual, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertCountInterpolatedStringHandler`1<TItem>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Collections.Generic.IEnumerable`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, System.Collections.Generic.IEnumerable`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, System.Memory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, System.ReadOnlyMemory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, System.ReadOnlySpan`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, System.Span`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int32 count, TItem[] collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Memory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlyMemory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlySpan`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Span`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TItem[] collection, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsExactInstanceOfTypeInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsExactInstanceOfTypeInterpolatedStringHandler`1<TArg>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsInstanceOfTypeInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsInstanceOfTypeInterpolatedStringHandler`1<TArg>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotExactInstanceOfTypeInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotExactInstanceOfTypeInterpolatedStringHandler`1<TArg>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotInstanceOfTypeInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertGenericIsNotInstanceOfTypeInterpolatedStringHandler`1<TArg>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsExactInstanceOfTypeInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsExactInstanceOfTypeInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, System.Type expectedType, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsFalseInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsFalseInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Nullable`1<System.Boolean> condition, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsInstanceOfTypeInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsInstanceOfTypeInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, System.Type expectedType, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotEmptyInterpolatedStringHandler`1<TItem>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Collections.Generic.IEnumerable`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Memory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlyMemory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlySpan`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Span`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TItem[] collection, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotExactInstanceOfTypeInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotExactInstanceOfTypeInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, System.Type wrongType, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotInstanceOfTypeInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotInstanceOfTypeInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, System.Type wrongType, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotNullInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNotNullInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNullInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsNullInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Object value, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsTrueInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertIsTrueInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Nullable`1<System.Boolean> condition, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreEqualInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Decimal expected, System.Decimal actual, System.Decimal delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Double expected, System.Double actual, System.Double delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int64 expected, System.Int64 actual, System.Int64 delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Single expected, System.Single actual, System.Single delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.String expected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.String expected, System.String actual, System.Boolean ignoreCase, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonGenericAreNotEqualInterpolatedStringHandler
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Decimal notExpected, System.Decimal actual, System.Decimal delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Double notExpected, System.Double actual, System.Double delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Int64 notExpected, System.Int64 actual, System.Int64 delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Single notExpected, System.Single actual, System.Single delta, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.String notExpected, System.String actual, System.Boolean ignoreCase, System.Globalization.CultureInfo culture, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.String notExpected, System.String actual, System.Boolean ignoreCase, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsAsyncInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsAsyncInterpolatedStringHandler`1<TException> where TException : System.Exception
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Func`1<System.Threading.Tasks.Task> action, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertNonStrictThrowsInterpolatedStringHandler`1<TException> where TException : System.Exception
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Action action, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Func`1<System.Object> action, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertSingleInterpolatedStringHandler`1<TItem>
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Collections.Generic.IEnumerable`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Memory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlyMemory`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.ReadOnlySpan`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Span`1<TItem> collection, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, TItem[] collection, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyAsyncInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyAsyncInterpolatedStringHandler`1<TException> where TException : System.Exception
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Func`1<System.Threading.Tasks.Task> action, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyInterpolatedStringHandler\`1

```text
readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.Assert+AssertThrowsExactlyInterpolatedStringHandler`1<TException> where TException : System.Exception
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Action action, out System.Boolean shouldAppend)
public System.Void .ctor(System.Int32 literalLength, System.Int32 formattedCount, System.Func`1<System.Object> action, out System.Boolean shouldAppend)
public System.Void AppendFormatted(System.Object value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value)
public System.Void AppendFormatted(System.ReadOnlySpan`1<System.Char> value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted(System.String value)
public System.Void AppendFormatted(System.String value, System.Int32 alignment = 0, System.String format = null)
public System.Void AppendFormatted<T>(T value)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment)
public System.Void AppendFormatted<T>(T value, System.Int32 alignment, System.String format)
public System.Void AppendFormatted<T>(T value, System.String format)
public System.Void AppendLiteral(System.String value)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssertExtensions

```text
static class Microsoft.VisualStudio.TestTools.UnitTesting.AssertExtensions
extension(Microsoft.VisualStudio.TestTools.UnitTesting.Assert _) public static System.Void That(System.Linq.Expressions.Expression`1<System.Func`1<System.Boolean>> condition, System.String message = null, System.String conditionExpression = null)
public static System.Void That(System.Linq.Expressions.Expression`1<System.Func`1<System.Boolean>> condition, System.String message = null, System.String conditionExpression = null)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssertFailedException

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.AssertFailedException : Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestAssertException
[obsolete: Legacy serialization support is deprecated since .NET 8] protected System.Void .ctor(System.Runtime.Serialization.SerializationInfo info, System.Runtime.Serialization.StreamingContext context)
public System.Void .ctor()
public System.Void .ctor(System.String msg)
public System.Void .ctor(System.String msg, System.Exception ex)
public System.String ActualText { get:public; }
public System.String ExpectedText { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.AssertInconclusiveException : Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestAssertException
[obsolete: Legacy serialization support is deprecated since .NET 8] protected System.Void .ctor(System.Runtime.Serialization.SerializationInfo info, System.Runtime.Serialization.StreamingContext context)
public System.Void .ctor()
public System.Void .ctor(System.String msg)
public System.Void .ctor(System.String msg, System.Exception ex)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.CIConditionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode)
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ClassCleanupAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.ClassCleanupAttribute : System.Attribute
public System.Void .ctor()
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior inheritanceBehavior)
public Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior InheritanceBehavior { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ClassInitializeAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.ClassInitializeAttribute : System.Attribute
public System.Void .ctor()
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior inheritanceBehavior)
public Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior InheritanceBehavior { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert
[obsolete error: CollectionAssert.Equals should not be used for Assertions. Please use CollectionAssert.AreEqual & overloads instead.] public static System.Boolean Equals(System.Object objA, System.Object objB)
[obsolete error: CollectionAssert.ReferenceEquals should not be used for Assertions. Please use CollectionAssert methods or Assert.AreSame & overloads instead.] public static System.Boolean ReferenceEquals(System.Object objA, System.Object objB)
public static System.Void AllItemsAreInstancesOfType(System.Collections.ICollection collection, System.Type expectedType)
public static System.Void AllItemsAreInstancesOfType(System.Collections.ICollection collection, System.Type expectedType, System.String message)
public static System.Void AllItemsAreNotNull(System.Collections.ICollection collection)
public static System.Void AllItemsAreNotNull(System.Collections.ICollection collection, System.String message)
public static System.Void AllItemsAreUnique(System.Collections.ICollection collection)
public static System.Void AllItemsAreUnique(System.Collections.ICollection collection, System.String message)
public static System.Void AreEqual(System.Collections.ICollection expected, System.Collections.ICollection actual)
public static System.Void AreEqual(System.Collections.ICollection expected, System.Collections.ICollection actual, System.Collections.IComparer comparer)
public static System.Void AreEqual(System.Collections.ICollection expected, System.Collections.ICollection actual, System.Collections.IComparer comparer, System.String message)
public static System.Void AreEqual(System.Collections.ICollection expected, System.Collections.ICollection actual, System.String message)
public static System.Void AreEquivalent(System.Collections.ICollection expected, System.Collections.ICollection actual)
public static System.Void AreEquivalent(System.Collections.ICollection expected, System.Collections.ICollection actual, System.String message)
public static System.Void AreEquivalent<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer)
public static System.Void AreEquivalent<T>(System.Collections.Generic.IEnumerable`1<T> expected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message)
public static System.Void AreNotEqual(System.Collections.ICollection notExpected, System.Collections.ICollection actual)
public static System.Void AreNotEqual(System.Collections.ICollection notExpected, System.Collections.ICollection actual, System.Collections.IComparer comparer)
public static System.Void AreNotEqual(System.Collections.ICollection notExpected, System.Collections.ICollection actual, System.Collections.IComparer comparer, System.String message)
public static System.Void AreNotEqual(System.Collections.ICollection notExpected, System.Collections.ICollection actual, System.String message)
public static System.Void AreNotEquivalent(System.Collections.ICollection notExpected, System.Collections.ICollection actual)
public static System.Void AreNotEquivalent(System.Collections.ICollection notExpected, System.Collections.ICollection actual, System.String message)
public static System.Void AreNotEquivalent<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer)
public static System.Void AreNotEquivalent<T>(System.Collections.Generic.IEnumerable`1<T> notExpected, System.Collections.Generic.IEnumerable`1<T> actual, System.Collections.Generic.IEqualityComparer`1<T> comparer, System.String message)
public static System.Void Contains(System.Collections.ICollection collection, System.Object element)
public static System.Void Contains(System.Collections.ICollection collection, System.Object element, System.String message)
public static System.Void DoesNotContain(System.Collections.ICollection collection, System.Object element)
public static System.Void DoesNotContain(System.Collections.ICollection collection, System.Object element, System.String message)
public static System.Void IsNotSubsetOf(System.Collections.ICollection subset, System.Collections.ICollection superset)
public static System.Void IsNotSubsetOf(System.Collections.ICollection subset, System.Collections.ICollection superset, System.String message)
public static System.Void IsSubsetOf(System.Collections.ICollection subset, System.Collections.ICollection superset)
public static System.Void IsSubsetOf(System.Collections.ICollection subset, System.Collections.ICollection superset, System.String message)
public static Microsoft.VisualStudio.TestTools.UnitTesting.CollectionAssert That { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialDataAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialDataAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSource
public System.Void .ctor()
public System.Collections.Generic.IEnumerable`1<System.Object[]> GetData(System.Reflection.MethodInfo methodInfo)
public System.String GetDisplayName(System.Reflection.MethodInfo methodInfo, System.Object[] data)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialRandomDataAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialRandomDataAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.ICombinatorialValuesProvider
public System.Void .ctor()
public static const System.Int32 NoSeed = 0
public System.Object[] GetValues(System.Reflection.ParameterInfo parameter)
public System.Int32 Count { get:public; set:public; }
public System.Int32 Maximum { get:public; set:public; }
public System.Int32 Minimum { get:public; set:public; }
public System.Int32 Seed { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialRangeAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialRangeAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.ICombinatorialValuesProvider
public System.Void .ctor(System.Int32 from, System.Int32 count)
public System.Void .ctor(System.Int32 from, System.Int32 to, System.Int32 step)
public System.Void .ctor(System.UInt32 from, System.UInt32 count)
public System.Void .ctor(System.UInt32 from, System.UInt32 to, System.UInt32 step)
public System.Object[] GetValues(System.Reflection.ParameterInfo parameter)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialValuesAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.CombinatorialValuesAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.ICombinatorialValuesProvider
public System.Void .ctor(System.Object[] values)
public System.Object[] GetValues(System.Reflection.ParameterInfo parameter)
public System.Object[] Values { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.ICombinatorialValuesProvider

```text
interface Microsoft.VisualStudio.TestTools.UnitTesting.Combinatorial.ICombinatorialValuesProvider
public abstract System.Object[] GetValues(System.Reflection.ParameterInfo parameter)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute

```text
abstract class Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute : System.Attribute
protected System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode)
public Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode Mode { get:public; }
public System.String IgnoreMessage { get:public; set:public; }
public abstract System.Boolean IsConditionMet { get:public; }
public abstract System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode Exclude = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode Include = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod Random = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod Sequential = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DataRowAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.DataRowAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSource, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceIgnoreCapability
public System.Void .ctor()
public System.Void .ctor(System.Object data)
public System.Void .ctor(System.Object[] data)
public System.Void .ctor(System.String[] stringArrayData)
public System.Collections.Generic.IEnumerable`1<System.Object[]> GetData(System.Reflection.MethodInfo methodInfo)
public virtual System.String GetDisplayName(System.Reflection.MethodInfo methodInfo, System.Object[] data)
public System.Object[] Data { get:public; }
public System.String ArgumentsDisplayName { get:public; set:public; }
public System.String DisplayName { get:public; set:public; }
public System.String IgnoreMessage { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DataSourceAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.DataSourceAttribute : System.Attribute
public System.Void .ctor(System.String connectionString, System.String tableName)
public System.Void .ctor(System.String dataSourceSettingName)
public System.Void .ctor(System.String providerInvariantName, System.String connectionString, System.String tableName, Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod dataAccessMethod)
public static readonly Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod DefaultDataAccessMethod
public static readonly System.String DefaultProviderName
public Microsoft.VisualStudio.TestTools.UnitTesting.DataAccessMethod DataAccessMethod { get:public; }
public System.String ConnectionString { get:public; }
public System.String DataSourceSettingName { get:public; }
public System.String ProviderInvariantName { get:public; }
public System.String TableName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DataTestMethodAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.DataTestMethodAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute
public System.Void .ctor(System.String callerFilePath = "", System.Int32 callerLineNumber = -1)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DelayBackoffType

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.DelayBackoffType
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DelayBackoffType Constant = 0
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DelayBackoffType Exponential = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DependsOnAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.DependsOnAttribute : System.Attribute
public System.Void .ctor(System.String testMethodName)
public System.Void .ctor(System.Type testClass)
public System.Void .ctor(System.Type testClass, System.String testMethodName)
public System.Boolean ProceedOnFailure { get:public; set:public; }
public System.String TestMethodName { get:public; }
public System.Type TestClass { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DescriptionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.DescriptionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute
public System.Void .ctor(System.String description)
public System.String Description { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DiscoverInternalsAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.DiscoverInternalsAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DoNotParallelizeAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.DoNotParallelizeAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSource, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceEmptyDataSourceExceptionInfo, Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceIgnoreCapability
public System.Void .ctor(System.String dynamicDataSourceName)
public System.Void .ctor(System.String dynamicDataSourceName, Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType dynamicDataSourceType)
public System.Void .ctor(System.String dynamicDataSourceName, System.Object[] dynamicDataSourceArguments)
public System.Void .ctor(System.String dynamicDataSourceName, System.Type dynamicDataDeclaringType)
public System.Void .ctor(System.String dynamicDataSourceName, System.Type dynamicDataDeclaringType, Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType dynamicDataSourceType)
public System.Void .ctor(System.String dynamicDataSourceName, System.Type dynamicDataDeclaringType, System.Object[] dynamicDataSourceArguments)
public System.Collections.Generic.IEnumerable`1<System.Object[]> GetData(System.Reflection.MethodInfo methodInfo)
public System.String GetDisplayName(System.Reflection.MethodInfo methodInfo, System.Object[] data)
public System.String DynamicDataDisplayName { get:public; set:public; }
public System.String IgnoreMessage { get:public; set:public; }
public System.Type DynamicDataDisplayNameDeclaringType { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceResolver

```text
static class Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceResolver
public static System.Void RegisterDataProvider(System.Type declaringType, System.String sourceName, Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType sourceType, System.Func`2<System.Object[], System.Object> dataProvider)
public static System.Void RegisterDisplayNameProvider(System.Type declaringType, System.String methodName, System.Func`3<System.Reflection.MethodInfo, System.Object[], System.String> displayNameProvider)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType AutoDetect = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType Field = 3
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType Method = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.DynamicDataSourceType Property = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ExecutableConditionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.ExecutableConditionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, System.String executable)
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, System.String executable, System.String[] arguments)
public System.Void .ctor(System.String executable)
public System.Void .ctor(System.String executable, System.String[] arguments)
public System.Collections.Generic.IReadOnlyList`1<System.String> Arguments { get:public; }
public System.Int32 TimeoutSeconds { get:public; set:public; }
public System.String Executable { get:public; }
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ExecutionScope

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.ExecutionScope
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ExecutionScope ClassLevel = 0
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ExecutionScope MethodLevel = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.GitHubWorkItemAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.GitHubWorkItemAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.WorkItemAttribute
public System.Void .ctor(System.String url)
public System.String Url { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.GlobalTestCleanupAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.GlobalTestCleanupAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.GlobalTestInitializeAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.GlobalTestInitializeAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSource

```text
interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSource
public abstract System.Collections.Generic.IEnumerable`1<System.Object[]> GetData(System.Reflection.MethodInfo methodInfo)
public abstract System.String GetDisplayName(System.Reflection.MethodInfo methodInfo, System.Object[] data)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceEmptyDataSourceExceptionInfo

```text
[experimental MSTESTEXP] interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceEmptyDataSourceExceptionInfo
[experimental MSTESTEXP] public abstract System.String GetPropertyOrMethodContainerTypeNameForEmptyDataSourceException(System.Reflection.MethodInfo testMethodInfo)
[experimental MSTESTEXP] public abstract System.String GetPropertyOrMethodNameForEmptyDataSourceException()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceIgnoreCapability

```text
interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataSourceIgnoreCapability
public abstract System.String IgnoreMessage { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestFilter

```text
[experimental MSTESTEXP] interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestFilter
[experimental MSTESTEXP] public abstract Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult Filter(Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterContext context)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ITestMethod

```text
interface Microsoft.VisualStudio.TestTools.UnitTesting.ITestMethod
public abstract System.Attribute[] GetAllAttributes()
public abstract System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult> InvokeAsync(System.Object[] arguments)
public abstract TAttributeType[] GetAttributes<TAttributeType>() where TAttributeType : System.Attribute
public abstract System.Object[] Arguments { get:public; }
public abstract System.Reflection.MethodInfo MethodInfo { get:public; }
public abstract System.Reflection.ParameterInfo[] ParameterTypes { get:public; }
public abstract System.String TestClassName { get:public; }
public abstract System.String TestMethodName { get:public; }
public abstract System.Type ReturnType { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.IgnoreAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.IgnoreAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor()
public System.Void .ctor(System.String message)
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior BeforeEachDerivedClass = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.InheritanceBehavior None = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Logging.Logger

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.Logging.Logger
public System.Void .ctor()
public static Microsoft.VisualStudio.TestTools.UnitTesting.Logging.Logger+LogMessageHandler OnLogMessage { add:public; remove:public; }
public static System.Void LogMessage(System.String format, System.Object[] args)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.Logging.Logger+LogMessageHandler

```text
delegate Microsoft.VisualStudio.TestTools.UnitTesting.Logging.Logger+LogMessageHandler
public System.Void .ctor(System.Object object, System.IntPtr method)
public virtual System.IAsyncResult BeginInvoke(System.String message, System.AsyncCallback callback, System.Object object)
public virtual System.Void EndInvoke(System.IAsyncResult result)
public virtual System.Void Invoke(System.String message)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.MemberConditionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.MemberConditionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, System.Type conditionType, System.String conditionMemberName)
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, System.Type conditionType, System.String conditionMemberName, System.String[] additionalConditionMemberNames)
public System.Void .ctor(System.Type conditionType, System.String conditionMemberName)
public System.Void .ctor(System.Type conditionType, System.String conditionMemberName, System.String[] additionalConditionMemberNames)
public System.Collections.Generic.IReadOnlyList`1<System.String> ConditionMemberNames { get:public; }
public System.Type ConditionType { get:public; }
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.OSConditionAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.OSConditionAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.ConditionBaseAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.ConditionMode mode, Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems operatingSystems)
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems operatingSystems)
public virtual System.Boolean IsConditionMet { get:public; }
public virtual System.String GroupName { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems FreeBSD = 8
public static const Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems Linux = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems OSX = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.OperatingSystems Windows = 4
```

### Microsoft.VisualStudio.TestTools.UnitTesting.OwnerAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.OwnerAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute
public System.Void .ctor(System.String owner)
public System.String Owner { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ParallelizeAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.ParallelizeAttribute : System.Attribute
public System.Void .ctor()
public Microsoft.VisualStudio.TestTools.UnitTesting.ExecutionScope Scope { get:public; set:public; }
public System.Int32 Workers { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.PriorityAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.PriorityAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute
public System.Void .ctor(System.Int32 priority)
public System.Int32 Priority { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ResourceAccessMode

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.ResourceAccessMode
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ResourceAccessMode Read = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.ResourceAccessMode ReadWrite = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.ResourceLockAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.ResourceLockAttribute : System.Attribute
public System.Void .ctor(System.String resource)
public Microsoft.VisualStudio.TestTools.UnitTesting.ResourceAccessMode Mode { get:public; set:public; }
public System.String Resource { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.RetryAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.RetryAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.RetryBaseAttribute
public System.Void .ctor(System.Int32 maxRetryAttempts)
protected-internal virtual System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.RetryResult> ExecuteAsync(Microsoft.VisualStudio.TestTools.UnitTesting.RetryContext retryContext)
public Microsoft.VisualStudio.TestTools.UnitTesting.DelayBackoffType BackoffType { get:public; set:public; }
public System.Int32 MaxRetryAttempts { get:public; }
public System.Int32 MillisecondsDelayBetweenRetries { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.RetryBaseAttribute

```text
abstract class Microsoft.VisualStudio.TestTools.UnitTesting.RetryBaseAttribute : System.Attribute
protected System.Void .ctor()
[experimental MSTESTEXP] protected-internal abstract System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.RetryResult> ExecuteAsync(Microsoft.VisualStudio.TestTools.UnitTesting.RetryContext retryContext)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.RetryContext

```text
[experimental MSTESTEXP] readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.RetryContext
[experimental MSTESTEXP] public Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[] FirstRunResults { get:public; }
[experimental MSTESTEXP] public System.Func`1<System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[]>> ExecuteTaskGetter { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.RetryResult

```text
[experimental MSTESTEXP] sealed class Microsoft.VisualStudio.TestTools.UnitTesting.RetryResult
[experimental MSTESTEXP] public System.Void .ctor()
[experimental MSTESTEXP] public System.Void AddResult(Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[] testResults)
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyList`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[]> AllResults { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.STATestClassAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.STATestClassAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestClassAttribute
public System.Void .ctor()
public virtual Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute GetTestMethodAttribute(Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute testMethodAttribute)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.STATestMethodAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.STATestMethodAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute testMethodAttribute)
public System.Void .ctor(System.String callerFilePath = "", System.Int32 callerLineNumber = -1)
protected virtual System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[]> ExecuteCoreAsync(Microsoft.VisualStudio.TestTools.UnitTesting.ITestMethod testMethod)
public virtual System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[]> ExecuteAsync(Microsoft.VisualStudio.TestTools.UnitTesting.ITestMethod testMethod)
public System.Boolean UseSTASynchronizationContext { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder InAnyOrder = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.SequenceOrder InOrder = 0
```

### Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert
[obsolete error: StringAssert.Equals should not be used for Assertions. Please use StringAssert methods or Assert.AreEqual & overloads instead.] public static System.Boolean Equals(System.Object objA, System.Object objB)
[obsolete error: StringAssert.ReferenceEquals should not be used for Assertions. Please use StringAssert methods or Assert.AreSame & overloads instead.] public static System.Boolean ReferenceEquals(System.Object objA, System.Object objB)
public static System.Void Contains(System.String value, System.String substring)
public static System.Void Contains(System.String value, System.String substring, System.String message)
public static System.Void Contains(System.String value, System.String substring, System.StringComparison comparisonType)
public static System.Void Contains(System.String value, System.String substring, System.StringComparison comparisonType, System.String message)
public static System.Void DoesNotMatch(System.String value, System.Text.RegularExpressions.Regex pattern)
public static System.Void DoesNotMatch(System.String value, System.Text.RegularExpressions.Regex pattern, System.String message)
public static System.Void EndsWith(System.String value, System.String substring)
public static System.Void EndsWith(System.String value, System.String substring, System.String message)
public static System.Void EndsWith(System.String value, System.String substring, System.StringComparison comparisonType)
public static System.Void EndsWith(System.String value, System.String substring, System.StringComparison comparisonType, System.String message)
public static System.Void Matches(System.String value, System.Text.RegularExpressions.Regex pattern)
public static System.Void Matches(System.String value, System.Text.RegularExpressions.Regex pattern, System.String message)
public static System.Void StartsWith(System.String value, System.String substring)
public static System.Void StartsWith(System.String value, System.String substring, System.String message)
public static System.Void StartsWith(System.String value, System.String substring, System.StringComparison comparisonType)
public static System.Void StartsWith(System.String value, System.String substring, System.StringComparison comparisonType, System.String message)
public static Microsoft.VisualStudio.TestTools.UnitTesting.StringAssert That { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures Arm = 4
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures Arm64 = 8
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures Armv6 = 128
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures LoongArch64 = 64
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures Ppc64le = 256
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures RiscV64 = 512
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures S390x = 32
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures Wasm = 16
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures X64 = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestArchitectures X86 = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestCategoryAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestCategoryAttribute : Microsoft.VisualStudio.TestTools.UnitTesting.TestCategoryBaseAttribute
public System.Void .ctor(System.String testCategory)
public virtual System.Collections.Generic.IList`1<System.String> TestCategories { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestCategoryBaseAttribute

```text
abstract class Microsoft.VisualStudio.TestTools.UnitTesting.TestCategoryBaseAttribute : System.Attribute
protected System.Void .ctor()
public abstract System.Collections.Generic.IList`1<System.String> TestCategories { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestClassAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.TestClassAttribute : System.Attribute
public System.Void .ctor()
public virtual Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute GetTestMethodAttribute(Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute testMethodAttribute)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestCleanupAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestCleanupAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestDataRow\`1

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestDataRow`1<T> : Microsoft.VisualStudio.TestTools.UnitTesting.ITestDataRow
public System.Void .ctor(T value)
public System.Collections.Generic.IList`1<System.String> TestCategories { get:public; set:public; }
public System.String ArgumentsDisplayName { get:public; set:public; }
public System.String DisplayName { get:public; set:public; }
public System.String IgnoreMessage { get:public; set:public; }
public T Value { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryAttribute : System.Attribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption discoveryOption)
public Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption DiscoveryOption { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption DuringDiscovery = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceDiscoveryOption DuringExecution = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceOptionsAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceOptionsAttribute : System.Attribute
public System.Void .ctor(Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy unfoldingStrategy)
public Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy UnfoldingStrategy { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy
public System.Byte value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy Auto = 0
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy Fold = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy Unfold = 1
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction

```text
[experimental MSTESTEXP] enum Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction
[experimental MSTESTEXP] public System.Int32 value__
[experimental MSTESTEXP] public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction Drop = 1
[experimental MSTESTEXP] public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction Run = 0
[experimental MSTESTEXP] public static const Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction Skip = 2
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterContext

```text
[experimental MSTESTEXP] sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterContext
[experimental MSTESTEXP] public System.Void .ctor()
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyList`1<System.Collections.Generic.KeyValuePair`2<System.String, System.String>> Traits { get:public; set:public; }
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyList`1<System.String> Categories { get:public; set:public; }
[experimental MSTESTEXP] public System.Collections.Generic.IReadOnlyList`1<System.String> ParameterTypeFullNames { get:public; set:public; }
[experimental MSTESTEXP] public System.Nullable`1<System.Int32> MethodArity { get:public; set:public; }
[experimental MSTESTEXP] public System.Nullable`1<System.Int32> Priority { get:public; set:public; }
[experimental MSTESTEXP] public System.String ClassName { get:public; set:public; }
[experimental MSTESTEXP] public System.String DisplayName { get:public; set:public; }
[experimental MSTESTEXP] public System.String FullyQualifiedName { get:public; set:public; }
[experimental MSTESTEXP] public System.String ManagedMethodName { get:public; set:public; }
[experimental MSTESTEXP] public System.String ManagedTypeName { get:public; set:public; }
[experimental MSTESTEXP] public System.String MethodName { get:public; set:public; }
[experimental MSTESTEXP] public System.String Namespace { get:public; set:public; }
[experimental MSTESTEXP] public System.String Source { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterProviderAttribute

```text
[experimental MSTESTEXP] sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterProviderAttribute : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.ITestFilterProviderAttribute
[experimental MSTESTEXP] public System.Void .ctor(System.Type filterType)
[experimental MSTESTEXP] public System.Type FilterType { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterProviderAttribute\`1

```text
[experimental MSTESTEXP] sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterProviderAttribute`1<TFilter> : System.Attribute, Microsoft.VisualStudio.TestTools.UnitTesting.ITestFilterProviderAttribute where TFilter : Microsoft.VisualStudio.TestTools.UnitTesting.ITestFilter, new()
[experimental MSTESTEXP] public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult

```text
[experimental MSTESTEXP] readonly struct Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult : System.IEquatable`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult>
[experimental MSTESTEXP] public System.Boolean Equals(Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult other)
[experimental MSTESTEXP] public static Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult Skip(System.String reason)
[experimental MSTESTEXP] public static System.Boolean op_Equality(Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult left, Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult right)
[experimental MSTESTEXP] public static System.Boolean op_Inequality(Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult left, Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult right)
[experimental MSTESTEXP] public virtual System.Boolean Equals(System.Object obj)
[experimental MSTESTEXP] public virtual System.Int32 GetHashCode()
[experimental MSTESTEXP] public Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterAction Action { get:public; }
[experimental MSTESTEXP] public System.String SkipReason { get:public; }
[experimental MSTESTEXP] public static Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult Drop { get:public; }
[experimental MSTESTEXP] public static Microsoft.VisualStudio.TestTools.UnitTesting.TestFilterResult Run { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestInitializeAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TestInitializeAttribute : System.Attribute
public System.Void .ctor()
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.TestMethodAttribute : System.Attribute
public System.Void .ctor(System.String callerFilePath = "", System.Int32 callerLineNumber = -1)
public virtual System.Threading.Tasks.Task`1<Microsoft.VisualStudio.TestTools.UnitTesting.TestResult[]> ExecuteAsync(Microsoft.VisualStudio.TestTools.UnitTesting.ITestMethod testMethod)
public Microsoft.VisualStudio.TestTools.UnitTesting.TestDataSourceUnfoldingStrategy UnfoldingStrategy { get:public; set:public; }
public System.Nullable`1<System.Int32> DeclaringLineNumber { get:public; }
public System.String DeclaringFilePath { get:public; }
public System.String DisplayName { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.TestPropertyAttribute : System.Attribute
public System.Void .ctor(System.String name, System.String value)
public System.String Name { get:public; }
public System.String Value { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TestResult

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.TestResult
public System.Void .ctor()
public Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Outcome { get:public; set:public; }
public System.Collections.Generic.IList`1<System.String> ResultFiles { get:public; set:public; }
public System.Exception TestFailureException { get:public; set:public; }
public System.Guid ExecutionId { get:public; set:public; }
public System.Guid ParentExecId { get:public; set:public; }
[obsolete error: This API is unused and has no effect.] public System.Int32 DatarowIndex { get:public; set:public; }
[obsolete error: This API is unused and has no effect.] public System.Int32 InnerResultsCount { get:public; set:public; }
[obsolete error: This API is unused and has no effect.] public System.Object ReturnValue { get:public; set:public; }
public System.String DebugTrace { get:public; set:public; }
public System.String DisplayName { get:public; set:public; }
public System.String LogError { get:public; set:public; }
public System.String LogOutput { get:public; set:public; }
public System.String TestContextMessages { get:public; set:public; }
public System.TimeSpan Duration { get:public; set:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.TimeoutAttribute

```text
sealed class Microsoft.VisualStudio.TestTools.UnitTesting.TimeoutAttribute : System.Attribute
public System.Void .ctor(System.Int32 timeout)
public System.Boolean CooperativeCancellation { get:public; set:public; }
public System.Int32 Timeout { get:public; }
```

### Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestAssertException

```text
abstract class Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestAssertException : System.Exception
protected System.Void .ctor()
[obsolete: Legacy serialization support is deprecated since .NET 8] protected System.Void .ctor(System.Runtime.Serialization.SerializationInfo info, System.Runtime.Serialization.StreamingContext context)
protected System.Void .ctor(System.String msg)
protected System.Void .ctor(System.String msg, System.Exception ex)
```

### Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome

```text
enum Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome
public System.Int32 value__
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Aborted = 6
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Error = 4
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Failed = 0
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Ignored = 10
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome InProgress = 3
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Inconclusive = 1
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome NotFound = 9
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome NotRunnable = 8
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Passed = 2
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Timeout = 5
public static const Microsoft.VisualStudio.TestTools.UnitTesting.UnitTestOutcome Unknown = 7
```

### Microsoft.VisualStudio.TestTools.UnitTesting.WellKnownResources

```text
static class Microsoft.VisualStudio.TestTools.UnitTesting.WellKnownResources
public static const System.String Console = "System.Console"
public static const System.String CurrentDirectory = "System.Environment.CurrentDirectory"
public static const System.String EnvironmentVariables = "System.Environment.Variables"
```

### Microsoft.VisualStudio.TestTools.UnitTesting.WorkItemAttribute

```text
class Microsoft.VisualStudio.TestTools.UnitTesting.WorkItemAttribute : System.Attribute
public System.Void .ctor(System.Int32 id)
public System.Int32 Id { get:public; }
```
