using Microsoft.Extensions.Logging;
using Microsoft.AspNetCore.Components.WebView.Maui;

namespace Diya.Presentation;

public static class MauiProgram
{
    public static MauiApp CreateMauiApp()
    {
        var builder = MauiApp.CreateBuilder();

        builder
            .UseMauiApp<App>();

#if ANDROID
        // Keep pinch gestures native and smooth inside the Android Blazor WebView.
        BlazorWebViewHandler.BlazorWebViewMapper.AppendToMapping("DiyaPinchZoom", (handler, view) =>
        {
            handler.PlatformView.Settings.SetSupportZoom(true);
            handler.PlatformView.Settings.BuiltInZoomControls = true;
            handler.PlatformView.Settings.DisplayZoomControls = false;
        });
#endif

        builder.Services.AddMauiBlazorWebView();

#if DEBUG
        builder.Services.AddBlazorWebViewDeveloperTools();
        builder.Logging.AddDebug();
#endif

        return builder.Build();
    }
}
