# Diya

Diya is an offline-first devotional reading app for Android, built with .NET 10, .NET MAUI and Blazor Hybrid.

## Current reader milestone

- देवता-आधारित भक्ति संग्रह: **हनुमान जी** और **माँ दुर्गा**।
- हिंदी में सम्पूर्ण पाठ: हनुमान चालीसा, सुन्दरकाण्ड, बजरंग बाण, संकटमोचन हनुमान अष्टक, दुर्गा चालीसा और जय अम्बे गौरी आरती।
- Full Ramayana, Bhagavad Gita, Puranas and other large scriptures are intentionally excluded.
- Reader view with section navigation and adjustable text size.
- Bookmarks per section.
- Save/remove books for offline access. Saved state and bookmarks are stored in the app's private data directory.
- Export a devotional text as a Hindi UTF-8 text file through Android's native share sheet.
- Search, saved-books view, reader typography and responsive layout.
- हिंदी UI और पाठ; कोई खाता या रनटाइम स्टोरेज अनुमति आवश्यक नहीं।
- उपयोगकर्ता के अनुरोध पर Android के उपलब्ध हिंदी टेक्स्ट-टू-स्पीच इंजन से पाठ सुनने और रोकने की सुविधा। आवाज़ की उपलब्धता/ऑफ़लाइन स्थिति डिवाइस की सेटिंग पर निर्भर है।
- ऐप में कोई रिमोट ऑडियो/कंटेंट डाउनलोड नहीं होता; इंटरनेट अनुमति हटाई गई है। YouTube लिंक बाहरी ऐप में खुलता है।

## Content and rights

The Sundarkand text is sourced from the [WirelessAlien Ramcharitmanas dataset](https://github.com/WirelessAlien/Ramcharitmanas), distributed under the Unlicense; its README acknowledges the IIT Kanpur Ramcharitmanas source. The Bajrang Baan and Sankat Mochan Hanuman Ashtak are traditional devotional compositions presented in commonly recited Hindi forms; textual variants exist across traditions. The existing Hanuman Chalisa follows a commonly recited Devanagari recension. Diya displays and exports Hindi devotional text only.

## YouTube launch pack

प्रचार सामग्री launch-pack/ में उपलब्ध है। मुख्य निर्देशिका: launch-pack/README.md।

## Build

Install the .NET 10 SDK and MAUI Android workload:

```bash
dotnet workload install maui-android
dotnet restore src/Diya.Presentation/Diya.Presentation.csproj
dotnet build src/Diya.Presentation/Diya.Presentation.csproj -f net10.0-android
```

## Workflows

- Android Build: builds and publishes the APK artifact.
- GitHub Release: separate manually dispatched workflow. Enter a semantic version (for example `1.0.1`) and the successful Android build run ID. The release is published as `Diya v1.0.1` with tag `v1.0.1`, APK + SHA-256 checksum, and GitHub-generated release notes describing changes since the previous release.
- Netlify Deploy: separate workflow for the web output.

These workflows remain separate; a release/deploy must use the artifact from the intended successful build run.

## Hanuman Chalisa content source

The complete Hindi Hanuman Chalisa entry includes the two opening dohas, all forty chaupais and the concluding doha. Its Devanagari recension was checked against the [Detailed Shri Hanuman Chalisa reference](https://ecology.yoga/wp-content/uploads/2022/02/Detailed-Shri-Hanuman-Chalisa-11p.pdf). The English lines in the app are original concise meanings written for Diya, not a reproduction of that PDF translation. Recitation link: [T-Series Bhakti Sagar – Hanuman Chalisa](https://www.youtube.com/watch?v=72gEgMbZ2Uk).
