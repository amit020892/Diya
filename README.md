# Diya

Diya is an offline-first devotional library for Android, built with .NET 10, .NET MAUI and Blazor Hybrid.

## First milestone: library home screen

The initial app screen presents five devotional collections:

- **Chalisa** — Hanuman, Shiv, Durga, Ganesh, Krishna, Ram and Shani Chalisa.
- **Ramayan & Ramcharitmanas** — Valmiki Ramayan, Ramcharitmanas, Sundarkand and the seven Kands.
- **Religious Books** — Bhagavad Gita, Bhagavatam, Vedas, Upanishads, Mahabharata and selected Puranas.
- **Aarti & Stotra** — selected Aartis and Stotras.
- **Mantras** — selected daily chants.

The home screen includes expandable category lists and an in-memory search. No account, network connection, database or runtime permission is required to display this first screen.

## Technology

- .NET 10
- .NET MAUI Blazor Hybrid
- Android (initial target)
- Razor components and CSS

## Build

Install the .NET 10 SDK and the MAUI Android workload:

```bash
dotnet workload install maui-android
dotnet restore src/Diya.Presentation/Diya.Presentation.csproj
dotnet build src/Diya.Presentation/Diya.Presentation.csproj -f net10.0-android
```

Open `src/Diya.Presentation/Diya.Presentation.csproj` in Visual Studio with the .NET MAUI workload installed to run on an Android emulator or device.

## Planned architecture

The first milestone intentionally keeps startup and the first screen small. Subsequent milestones will introduce:

- `Diya.Domain` — categories, books, chapters and verses.
- `Diya.Application` — library/search use cases and contracts.
- `Diya.Infrastructure` — bundled JSON content and SQLite persistence.
- `Diya.Presentation` — MAUI Blazor Hybrid UI and dependency injection.
- Automated tests and Android build/release workflows.

Content will be added with edition, source and rights/provenance metadata. The initial list is navigation/catalogue data, not a claim that the full text of each work is included.
