namespace Diya.Presentation;

public partial class App : Application
{
    public App()
    {
        InitializeComponent();
    }

    protected override Window CreateWindow(IActivationState? activationState)
    {
        var window = new Window(new MainPage());
        window.Stopped += (_, _) => DiyaSpeech.Stop();
        window.Deactivated += (_, _) => DiyaSpeech.Stop();
        return window;
    }
}
