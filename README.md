# Diya

Diya is an offline-first devotional reading app for Android, built with .NET 10, .NET MAUI and Blazor Hybrid.

## Current reader milestone

- Deity-based devotional catalogue. Current category: **हनुमान जी**.
- Complete Hindi devotional texts: हनुमान चालीसा, सुन्दरकाण्ड, बजरंग बाण और संकटमोचन हनुमान अष्टक.
- Full Ramayana, Bhagavad Gita, Puranas and other large scriptures are intentionally excluded.
- Reader view with section navigation and adjustable text size.
- Bookmarks per section.
- Save/remove books for offline access. Saved state and bookmarks are stored in the app's private data directory.
- Export a devotional text as a Hindi UTF-8 text file through Android's native share sheet.
- Search, saved-books view, reader typography and responsive layout.
- No account or runtime storage permission required.

## Content and rights

The Sundarkand text is sourced from the [WirelessAlien Ramcharitmanas dataset](https://github.com/WirelessAlien/Ramcharitmanas), distributed under the Unlicense; its README acknowledges the IIT Kanpur Ramcharitmanas source. The Bajrang Baan and Sankat Mochan Hanuman Ashtak are traditional devotional compositions presented in commonly recited Hindi forms; textual variants exist across traditions. The existing Hanuman Chalisa follows a commonly recited Devanagari recension. Diya displays and exports Hindi devotional text only.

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

## Hanuman Chalisa content source

The complete Hindi Hanuman Chalisa entry includes the two opening dohas, all forty chaupais and the concluding doha. Its Devanagari recension was checked against the [Detailed Shri Hanuman Chalisa reference](https://ecology.yoga/wp-content/uploads/2022/02/Detailed-Shri-Hanuman-Chalisa-11p.pdf). The English lines in the app are original concise meanings written for Diya, not a reproduction of that PDF translation. Recitation link: [T-Series Bhakti Sagar – Hanuman Chalisa](https://www.youtube.com/watch?v=72gEgMbZ2Uk).
