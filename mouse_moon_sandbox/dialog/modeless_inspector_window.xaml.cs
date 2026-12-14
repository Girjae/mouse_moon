using System;
using System.Windows;

namespace mouse_moon_sandbox.dialog
{
    public partial class modeless_inspector_window_t : Window
    {
        private int my_ping_count = 0;

        public event Action<int>? me_ping_requested;

        public modeless_inspector_window_t()
        {
            InitializeComponent();
        }

        public void inspector_Reset_counter()
        {
            my_ping_count = 0;
            ui_ping_count_text.Text = "Inspector Pings: 0";
            ui_last_ping_text.Text = "Reset";
        }

        private void on_ping_clicked_( object sender, RoutedEventArgs e )
        {
            my_ping_count++;
            ui_ping_count_text.Text = $"Inspector Pings: {my_ping_count}";
            ui_last_ping_text.Text = $"Last ping at {DateTime.Now:HH:mm:ss}";
            me_ping_requested?.Invoke( my_ping_count );
        }

        private void on_close_clicked_( object sender, RoutedEventArgs e )
        {
            Close();
        }
    }
}

