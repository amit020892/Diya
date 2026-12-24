using Microsoft.Maui.Media;
namespace Diya.Presentation;
/// <summary>Uses the Android device's installed speech engine. Diya does not download or stream audio.</summary>
public static class DiyaSpeech
{
    private static CancellationTokenSource? current;
    public static async Task SpeakAsync(string text, Locale locale)
    {
        Stop();
        var source = new CancellationTokenSource();
        current = source;
        try
        {
            await TextToSpeech.Default.SpeakAsync(text,
                new SpeechOptions { Locale = locale, Rate = 0.9f, Pitch = 1.0f, Volume = 1.0f }, source.Token);
        }
        finally
        {
            if (ReferenceEquals(current, source)) current = null;
            source.Dispose();
        }
    }
    public static void Stop()
    {
        var source = Interlocked.Exchange(ref current, null);
        if (source is null) return;
        try { source.Cancel(); } catch (ObjectDisposedException) { }
    }
}