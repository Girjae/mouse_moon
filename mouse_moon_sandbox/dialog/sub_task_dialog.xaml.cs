using System.Windows;

namespace mouse_moon_sandbox.dialog
{
    public partial class sub_task_dialog_t : Window
    {
        public bool mp_apply_filter_flag => ui_apply_filter_checkbox.IsChecked == true;
        public string mp_note_text => ui_note_textbox.Text.Trim();

        public sub_task_dialog_t( string initial_note )
        {
            InitializeComponent();
            if ( !string.IsNullOrWhiteSpace( initial_note ) )
            {
                ui_note_textbox.Text = initial_note;
            }
        }

        private void on_confirm_clicked_( object sender, RoutedEventArgs e )
        {
            DialogResult = true;
            Close();
        }

        private void on_cancel_clicked_( object sender, RoutedEventArgs e )
        {
            DialogResult = false;
            Close();
        }
    }
}

