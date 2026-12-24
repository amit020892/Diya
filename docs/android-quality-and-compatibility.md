# Android quality and compatibility plan

This document records the Android platform guidance reviewed for Diya and the concrete decisions applied in the next build.

## User experience and rendering

- Avoid page-wide entrance animations on each Blazor conditional render. Recreating a page with a fade animation can look like flicker; navigation should present the next stable screen immediately.
- Keep touch feedback short and lightweight; respect Android's reduced-motion accessibility preference.
- Keep the collection in its own scroll viewport and use native momentum/overscroll behaviour.
- Keep the startup carousel limited to the branded startup overlay. Stop its interval as soon as the overlay begins closing so it does not continue consuming CPU after startup.
- Do not hold the user on a fixed splash timer longer than necessary. The branded overlay has a short 5-second minimum while the WebView initializes, then closes as soon as the app signals readiness.
- Avoid adding analytics, polling, background timers, remote fonts, or remote content downloads for core reading.

Android's rendering guidance identifies frames taking more than 16 ms as slow at 60 Hz and frames over 700 ms as frozen. It recommends moving long-running work off the UI thread and testing cold starts and slower devices:
- https://developer.android.com/topic/performance/vitals/render
- https://developer.android.com/topic/performance/issues/render

## Device compatibility

- The project uses .NET 10 MAUI Blazor Hybrid. Microsoft's supported-platform guidance states MAUI Blazor apps on .NET 9/10 require Android 7.0 (API 24) or later.
- The project previously declared API 23. That is below the documented MAUI Blazor minimum, so the next build declares API 24.
- Android 7.0 is substantially older than three years, so this still supports many older phones. The app should not raise its minimum version without a demonstrated dependency.
- Keep content bundled as local MAUI assets and app state stored locally. Internet access should not be needed for browsing devotional text; optional external YouTube links remain an explicit user action.

References:
- https://learn.microsoft.com/dotnet/maui/supported-platforms
- https://learn.microsoft.com/dotnet/maui/whats-new/dotnet-10
- https://developer.android.com/docs/quality-guidelines/build-for-billions/device-capacity

## Validation targets

- Build and install on Android API 24 and a recent Android release.
- Check cold start, library-to-reader and reader-to-library transitions, scrolling, font scaling, and reduced-motion settings.
- Prefer release-build testing on a slower physical device. A successful CI build alone does not prove smoothness on every handset.
