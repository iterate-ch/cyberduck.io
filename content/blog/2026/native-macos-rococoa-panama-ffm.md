Title: Faster native calls on macOS with Rococoa and Panama
Date: 2026-12-14 14:00
Modified: 2026-12-14 14:00
Category: Cyberduck
Categories: Cyberduck, Mountain Duck
Author: David Kocher
Slug: native-macos-rococoa-panama-ffm
Summary: Cyberduck and Mountain Duck on macOS are written in Java but use the native Cocoa API for their user interface and system integration. The bridge that makes this possible, Rococoa, now uses the Java Foreign Function & Memory API and makes calls into Objective-C up to 20 times faster.

[Cyberduck](https://cyberduck.io/) and [Mountain Duck](https://mountainduck.io/) share a common core written in Java. It implements all the protocols, transfers, synchronization and encryption, and is the same on macOS and Windows. On macOS, the user interface is not drawn by a Java toolkit. Windows, outline views, toolbars and sheets are regular AppKit controls, and system integration such as the Keychain, file icons, Quick Look and notifications uses the native frameworks directly. The apps look and behave like any other Mac app.

## Calling Cocoa from Java

The bridge between Java and Objective-C is [Rococoa](https://github.com/iterate-ch/rococoa). Classes such as `NSWindow` or `NSOutlineView` are declared as Java interfaces, and calling a method on such an interface sends the corresponding Objective-C message through `objc_msgSend`. In the other direction, Java objects can act as delegates and data sources and receive callbacks from AppKit. Core Foundation types like strings are converted between both worlds, and retain and release calls keep the lifetime of native objects in sync with the Java garbage collector.

Rococoa was originally written by Duncan McGregor. We have maintained it for many years as the foundation of the macOS apps. Until now, every native call went through [JNA](https://github.com/java-native-access/jna) and [libffi](https://github.com/libffi/libffi). JNA is flexible, but it looks up and converts arguments reflectively on each call. A single message to a native object took about a microsecond. Filling an outline view with thousands of files, reading their attributes or updating the progress of many transfers adds up to a large number of such calls.

## The Foreign Function & Memory API

Java 22 introduced the [Foreign Function & Memory API](https://openjdk.org/jeps/454), developed in Project Panama. It lets Java call native functions through method handles that are bound once with their exact signature. The JIT compiler can then inline these calls much like a regular Java method.

With [rococoa#113](https://github.com/iterate-ch/rococoa/pull/113), released in [Rococoa 0.11.0](https://github.com/iterate-ch/rococoa/releases/tag/0.11.0), Rococoa binds `objc_msgSend` once for each distinct signature of argument and return types and keeps the handle for later calls. The same applies to the Core Foundation and runtime functions used most often, such as `CFRetain`, `CFRelease`, string conversion, `objc_getClass` and `sel_registerName`. Variadic calls and structures returned by value still go through JNA.

## Performance

Measured with JMH on Java 25 on Apple Silicon. Average time per call in nanoseconds, lower is better.

| Call | JNA (before) | Foreign Function & Memory |
|---|---:|---:|
| `number.intValue()` | 995 | **44** (22.7× faster) |
| `number.doubleValue()` | 983 | **49** (20.2× faster) |
| `number.compare(other)` | 1527 | **201** (7.6× faster) |
| `string.isEqualToString(…)` | 9839 | **1242** (7.9× faster) |
| `string.lowercaseString()` | 7256 | **1551** (4.7× faster) |
| `CFRetain` + `CFRelease` | 1002 | **16** (61× faster) |
| Convert Java string to `CFString` | 3156 | **233** (13.5× faster) |
| Convert `CFString` to Java string | 3009 | **82** (36.7× faster) |

Calls that return objects still spend most of their time creating Java proxies and in the autorelease pool, so the gain is smaller there. Simple calls with primitive arguments and results are now more than 20 times faster.

## Full coverage of Foundation and AppKit

Faster calls are one half of the work. The other half is which classes can be called at all. Until now, every Cocoa class used from Java had to be declared by hand as a Java interface, and Rococoa itself only shipped mappings for a small selection of Foundation and AppKit classes. Anything else, a new API in a recent macOS release or a method not yet declared, first had to be written down with the matching Objective-C signature. Complete coverage of both frameworks has been an [open issue](https://github.com/iterate-ch/rococoa/issues/4) since 2015.

With [rococoa#119](https://github.com/iterate-ch/rococoa/pull/119), the mappings are generated from the headers of the macOS SDK. A new generator parses the Foundation and AppKit headers with libclang from Xcode and writes all classes, protocols, categories, enumerations, constants and functions as Java sources into the new modules `rococoa-foundation` and `rococoa-appkit`. That is more than 1,300 Java types, with method signatures exactly as declared in the headers, availability documented with `@since` and deprecated API marked with `@Deprecated`. When a new SDK ships with Xcode, running the generator again picks up the new API.

A test checks the generated mappings against the Objective-C runtime: all functions, constants and enumerations resolve, every class can be wrapped, and more than 13,000 selectors are implemented by the class or a subclass. The hand-written mappings are removed, and conveniences not declared in the headers are left to applications, which extend the generated interfaces.

## Coming to Cyberduck and Mountain Duck

Rococoa 0.11.0 is integrated in Cyberduck with [cyberduck#18912](https://github.com/iterate-ch/cyberduck/pull/18912) for the macOS application and the [command line interface](https://duck.sh/). This requires bundling Java 25 as the runtime. As both apps call into Cocoa all the time, browsing large folders and updating the user interface during transfers will benefit. Mountain Duck will follow with the same changes.

Rococoa is open source and licensed under the [LGPL](https://github.com/iterate-ch/rococoa/blob/master/COPYING.LESSER). If you build Mac apps in Java yourself, adding the `rococoa-ffm` module as a dependency from [Rococoa 0.11.0](https://github.com/iterate-ch/rococoa/releases/tag/0.11.0) is all it takes to use the new backend.
