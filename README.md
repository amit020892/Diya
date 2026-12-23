# Diya

Diya is an offline-first devotional reading app for Android, built with .NET 10, .NET MAUI and Blazor Hybrid.

## Current reader milestone

- Bilingual Hindi / English reading toggle.
- Starter library with Bhagavad Gita, Hanuman Chalisa, Ramcharitmanas, Gayatri Mantra and Shiva Purana.
- Reader view with chapter/section navigation and adjustable text size.
- Bookmarks per section.
- Save/remove books for offline access. Saved state and bookmarks are stored in the app's private data directory.
- Export a book as a UTF-8 text file through Android's native share sheet. The user can choose a compatible destination app (including a file manager/cloud drive) to keep a copy.
- Search, saved-books view, reader typography and responsive layout.
- No account or runtime storage permission required.

## Content and rights

The bundled texts in this milestone are deliberately starter selections and editorial introductions, not complete editions of the listed scriptures. The Bhagavad Gita, Hanuman Chalisa, Ramcharitmanas and other works have multiple editions and translations. Before adding complete texts, Diya must record the source edition, language/translator, public-domain or open licence status, and attribution. Modern copyrighted translations must not be redistributed without permission. Hindi and English explanatory passages in the starter reader are original concise renderings.

## Build

Install the .NET 10 SDK and MAUI Android workload:

```bash
dotnet workload install maui-android
dotnet restore src/Diya.Presentation/Diya.Presentation.csproj
dotnet build src/Diya.Presentation/Diya.Presentation.csproj -f net10.0-android
```

## Workflows

- Android Build: builds and publishes the APK artifact.
- GitHub Release: separate manually dispatched workflow that packages a selected successful build artifact.
- Netlify Deploy: separate workflow for the web output.

These workflows remain separate; a release/deploy must use the artifact from the intended successful build run.
