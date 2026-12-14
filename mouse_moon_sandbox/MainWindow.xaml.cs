using System;
using System.Collections.ObjectModel;
using System.Threading;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Shapes;
using System.Windows.Threading;
using mouse_moon_sandbox.dialog;

namespace mouse_moon_sandbox
{
    public partial class MainWindow : Window
    {
        private const int MAX_EVENT_LOG_COUNT = 200;
        private const int SCROLL_TEST_ITEM_COUNT = 30;
        private const string BASE_TITLE = "Mouse Moon Sandbox - Auto-Test Target";

        private readonly ObservableCollection<string> my_event_log_list = new();

        private int my_left_click_count = 0;
        private int my_double_click_count = 0;
        private int my_right_click_count = 0;
        private int my_sub_dialog_confirmed_count = 0;
        private int my_inspector_ping_count = 0;
        private int my_list_double_click_count = 0;
        private int my_title_variant_index = 0;

        private string my_last_submitted_text = "(none)";
        private string my_last_sub_note_text = string.Empty;
        private string my_selected_combo_text = "Preset 01";
        private string my_selected_list_text = "(none)";
        private bool my_resetting_flag = false;
        private bool my_dragging_roi_flag = false;
        private Point my_roi_start_px;
        private Rect my_roi_rect_px = Rect.Empty;

        private modeless_inspector_window_t? my_inspector_window = null;

        public MainWindow()
        {
            InitializeComponent();
            ui_event_log_listbox.ItemsSource = my_event_log_list;
            sandbox_Populate_scroll_controls_();
            sandbox_Log_event_( "Sandbox initialized (ready for Mouse Moon MCP auto-testing)." );
        }

        private void on_window_closed_( object? sender, EventArgs e )
        {
            if ( my_inspector_window != null )
            {
                my_inspector_window.Close();
                my_inspector_window = null;
            }
        }

        private void on_left_click_clicked_( object sender, RoutedEventArgs e )
        {
            my_left_click_count++;
            ui_left_count_text.Text = $"Count: {my_left_click_count}";
            sandbox_Set_status_( $"LEFT CLICK #{my_left_click_count}", Color.FromRgb( 96, 208, 255 ) );
            sandbox_Log_event_( $"LeftClick count={my_left_click_count}" );
        }

        private void on_double_click_box_mouse_down_( object sender, MouseButtonEventArgs e )
        {
            if ( e.ClickCount != 2 )
                return;

            my_double_click_count++;
            ui_double_count_text.Text = $"Count: {my_double_click_count}";
            ui_double_click_box.Background = ( my_double_click_count % 2 == 1 )
                ? new SolidColorBrush( Color.FromRgb( 92, 70, 22 ) )
                : new SolidColorBrush( Color.FromRgb( 62, 50, 25 ) );
            sandbox_Set_status_( $"DOUBLE CLICK #{my_double_click_count}", Color.FromRgb( 255, 196, 77 ) );
            sandbox_Log_event_( $"DoubleClick count={my_double_click_count}" );
        }

        private void on_right_click_box_mouse_down_( object sender, MouseButtonEventArgs e )
        {
            my_right_click_count++;
            ui_right_count_text.Text = $"Count: {my_right_click_count}";
            ui_right_click_box.Background = ( my_right_click_count % 2 == 1 )
                ? new SolidColorBrush( Color.FromRgb( 79, 46, 114 ) )
                : new SolidColorBrush( Color.FromRgb( 53, 36, 74 ) );
            sandbox_Set_status_( $"RIGHT CLICK #{my_right_click_count}", Color.FromRgb( 197, 155, 255 ) );
            sandbox_Log_event_( $"RightClick count={my_right_click_count}" );
        }

        private void on_input_textbox_key_down_( object sender, KeyEventArgs e )
        {
            if ( e.Key == Key.Enter )
            {
                sandbox_Submit_text_();
                e.Handled = true;
            }
        }

        private void on_submit_text_clicked_( object sender, RoutedEventArgs e )
        {
            sandbox_Submit_text_();
        }

        private void sandbox_Submit_text_()
        {
            my_last_submitted_text = ui_input_textbox.Text.Trim();
            ui_submitted_result_text.Text = $"Last Submitted: {my_last_submitted_text}";
            sandbox_Set_status_( $"TEXT SUBMITTED", Color.FromRgb( 72, 224, 180 ) );
            sandbox_Log_event_( $"TextSubmitted value='{my_last_submitted_text}'" );
        }

        private void on_toggle_title_clicked_( object sender, RoutedEventArgs e )
        {
            my_title_variant_index = ( my_title_variant_index + 1 ) % 3;
            Title = my_title_variant_index switch
            {
                1 => $"{BASE_TITLE} [Doc #1]",
                2 => $"{BASE_TITLE} [Doc #2]",
                _ => BASE_TITLE
            };
            sandbox_Set_status_( $"TITLE UPDATED (#{my_title_variant_index})", Color.FromRgb( 96, 208, 255 ) );
            sandbox_Log_event_( $"TitleChanged title='{Title}'" );
        }

        private void on_copy_state_clicked_( object sender, RoutedEventArgs e )
        {
            try
            {
                string summary = sandbox_Build_state_summary_();
                Clipboard.SetText( summary );
                sandbox_Set_status_( "STATE COPIED TO CLIPBOARD", Color.FromRgb( 72, 224, 180 ) );
                sandbox_Log_event_( $"ClipboardCopied '{summary}'" );
            }
            catch ( Exception ex )
            {
                oops_sandbox_error_( "on_copy_state_clicked_", ex );
            }
        }

        private void on_reset_all_clicked_( object sender, RoutedEventArgs e )
        {
            my_resetting_flag = true;
            try
            {
                my_left_click_count = 0;
                my_double_click_count = 0;
                my_right_click_count = 0;
                my_sub_dialog_confirmed_count = 0;
                my_inspector_ping_count = 0;
                my_list_double_click_count = 0;
                my_title_variant_index = 0;
                my_last_submitted_text = "(none)";
                my_last_sub_note_text = string.Empty;
                my_selected_combo_text = "Preset 01";
                my_selected_list_text = "(none)";
                my_roi_rect_px = Rect.Empty;

                Title = BASE_TITLE;
                ui_left_count_text.Text = "Count: 0";
                ui_double_count_text.Text = "Count: 0";
                ui_right_count_text.Text = "Count: 0";
                ui_double_click_box.Background = new SolidColorBrush( Color.FromRgb( 62, 50, 25 ) );
                ui_right_click_box.Background = new SolidColorBrush( Color.FromRgb( 53, 36, 74 ) );
                ui_input_textbox.Text = "SANDBOX-OK-2026";
                ui_submitted_result_text.Text = "Last Submitted: (none)";
                ui_sub_window_result_text.Text = "Sub Dialog Confirmed: 0 | Inspector Pings: 0";
                ui_roi_selection_rect.Visibility = Visibility.Collapsed;
                ui_roi_coords_text.Text = "ROI: (none)";

                if ( ui_preset_combobox.Items.Count > 0 )
                {
                    ui_preset_combobox.SelectedIndex = 0;
                }
                ui_series_listbox.SelectedIndex = -1;
                if ( ui_series_listbox.Items.Count > 0 )
                {
                    ui_series_listbox.ScrollIntoView( ui_series_listbox.Items[ 0 ] );
                }
                sandbox_Update_selection_summary_();

                my_inspector_window?.inspector_Reset_counter();
                my_event_log_list.Clear();
                sandbox_Set_status_( "RESET COMPLETE", Color.FromRgb( 72, 224, 180 ) );
                sandbox_Log_event_( "ResetAll completed." );
            }
            finally
            {
                my_resetting_flag = false;
            }
        }

        private void on_open_modal_clicked_( object sender, RoutedEventArgs e )
        {
            sandbox_Log_event_( "Opening modal sub-dialog ('Sandbox Sub-Task Dialog')..." );
            var dialog = new sub_task_dialog_t( string.IsNullOrEmpty( my_last_sub_note_text ) ? "SUB-OK-01" : my_last_sub_note_text )
            {
                Owner = this
            };

            bool? dialog_result = dialog.ShowDialog();
            if ( dialog_result == true )
            {
                my_sub_dialog_confirmed_count++;
                my_last_sub_note_text = dialog.mp_note_text;
                sandbox_Update_sub_window_summary_();
                sandbox_Set_status_( $"SUB DIALOG CONFIRMED (#{my_sub_dialog_confirmed_count})", Color.FromRgb( 72, 224, 180 ) );
                sandbox_Log_event_( $"SubDialog Confirmed count={my_sub_dialog_confirmed_count} filter={dialog.mp_apply_filter_flag} note='{dialog.mp_note_text}'" );
            }
            else
            {
                sandbox_Set_status_( "SUB DIALOG CANCELLED", Color.FromRgb( 255, 196, 77 ) );
                sandbox_Log_event_( "SubDialog Cancelled" );
            }
        }

        private void on_open_modeless_clicked_( object sender, RoutedEventArgs e )
        {
            if ( my_inspector_window != null && my_inspector_window.IsLoaded )
            {
                my_inspector_window.Activate();
                sandbox_Log_event_( "Activated existing modeless inspector window." );
                return;
            }

            my_inspector_window = new modeless_inspector_window_t();
            my_inspector_window.me_ping_requested += on_inspector_ping_;
            my_inspector_window.Closed += ( s, args ) =>
            {
                if ( my_inspector_window != null )
                {
                    my_inspector_window.me_ping_requested -= on_inspector_ping_;
                    my_inspector_window = null;
                }
                sandbox_Log_event_( "Modeless inspector window closed." );
            };
            my_inspector_window.Show();
            sandbox_Set_status_( "MODELESS INSPECTOR OPENED", Color.FromRgb( 255, 196, 77 ) );
            sandbox_Log_event_( "Opened modeless inspector window ('Sandbox Modeless Inspector')." );
        }

        private void on_inspector_ping_( int ping_count )
        {
            my_inspector_ping_count = ping_count;
            sandbox_Update_sub_window_summary_();
            sandbox_Set_status_( $"INSPECTOR PING #{ping_count}", Color.FromRgb( 255, 196, 77 ) );
            sandbox_Log_event_( $"InspectorPing count={ping_count}" );
        }

        private void on_freeze_short_clicked_( object sender, RoutedEventArgs e )
        {
            sandbox_Run_ui_freeze_( 3000 );
        }

        private void on_freeze_hung_clicked_( object sender, RoutedEventArgs e )
        {
            sandbox_Run_ui_freeze_( 6000 );
        }

        // 의도적으로 UI 스레드를 점유해 IsHungAppWindow 및 프리징 관측 시나리오를 재현한다.
        private void sandbox_Run_ui_freeze_( int freeze_ms )
        {
            if ( freeze_ms <= 0 )
                return;

            sandbox_Set_status_( $"FREEZING UI ({freeze_ms}ms)...", Color.FromRgb( 255, 107, 107 ) );
            sandbox_Log_event_( $"UiFreeze start duration_ms={freeze_ms}" );

            // Sleep 직전 상태 텍스트와 로그가 화면에 먼저 그려지도록 Dispatcher 프레임을 한 번 비운다.
            Dispatcher.Invoke( () => { }, DispatcherPriority.Render );
            Thread.Sleep( freeze_ms );

            sandbox_Set_status_( $"RECOVERED FROM {freeze_ms}ms FREEZE", Color.FromRgb( 72, 224, 180 ) );
            sandbox_Log_event_( $"UiFreeze recovered duration_ms={freeze_ms}" );
        }

        private void on_roi_canvas_size_changed_( object sender, SizeChangedEventArgs e )
        {
            roi_Draw_grid_background_();
        }

        private void on_roi_canvas_mouse_down_( object sender, MouseButtonEventArgs e )
        {
            my_dragging_roi_flag = true;
            my_roi_start_px = e.GetPosition( ui_roi_canvas );
            ui_roi_canvas.CaptureMouse();
            roi_Update_selection_rect_( my_roi_start_px, my_roi_start_px );
        }

        private void on_roi_canvas_mouse_move_( object sender, MouseEventArgs e )
        {
            if ( !my_dragging_roi_flag )
                return;

            Point current_px = e.GetPosition( ui_roi_canvas );
            roi_Update_selection_rect_( my_roi_start_px, current_px );
        }

        private void on_roi_canvas_mouse_up_( object sender, MouseButtonEventArgs e )
        {
            if ( !my_dragging_roi_flag )
                return;

            my_dragging_roi_flag = false;
            ui_roi_canvas.ReleaseMouseCapture();

            Point end_px = e.GetPosition( ui_roi_canvas );
            roi_Update_selection_rect_( my_roi_start_px, end_px );

            if ( my_roi_rect_px.Width >= 4.0 && my_roi_rect_px.Height >= 4.0 )
            {
                sandbox_Set_status_( "ROI SELECTED", Color.FromRgb( 72, 224, 180 ) );
                sandbox_Log_event_(
                    $"RoiSelected ({my_roi_rect_px.Left:F0},{my_roi_rect_px.Top:F0})-({my_roi_rect_px.Right:F0},{my_roi_rect_px.Bottom:F0}) size={my_roi_rect_px.Width:F0}x{my_roi_rect_px.Height:F0}" );
            }
            else
            {
                ui_roi_selection_rect.Visibility = Visibility.Collapsed;
                my_roi_rect_px = Rect.Empty;
                ui_roi_coords_text.Text = "ROI: (none)";
            }
        }

        private void on_clear_roi_clicked_( object sender, RoutedEventArgs e )
        {
            my_roi_rect_px = Rect.Empty;
            ui_roi_selection_rect.Visibility = Visibility.Collapsed;
            ui_roi_coords_text.Text = "ROI: (none)";
            sandbox_Log_event_( "RoiCleared" );
        }

        private void roi_Update_selection_rect_( Point p1_px, Point p2_px )
        {
            double max_w = Math.Max( 1.0, ui_roi_canvas.ActualWidth );
            double max_h = Math.Max( 1.0, ui_roi_canvas.ActualHeight );

            double x1 = Math.Clamp( p1_px.X, 0.0, max_w );
            double y1 = Math.Clamp( p1_px.Y, 0.0, max_h );
            double x2 = Math.Clamp( p2_px.X, 0.0, max_w );
            double y2 = Math.Clamp( p2_px.Y, 0.0, max_h );

            double left = Math.Min( x1, x2 );
            double top = Math.Min( y1, y2 );
            double width = Math.Abs( x2 - x1 );
            double height = Math.Abs( y2 - y1 );

            my_roi_rect_px = new Rect( left, top, width, height );
            Canvas.SetLeft( ui_roi_selection_rect, left );
            Canvas.SetTop( ui_roi_selection_rect, top );
            ui_roi_selection_rect.Width = width;
            ui_roi_selection_rect.Height = height;
            ui_roi_selection_rect.Visibility = Visibility.Visible;

            ui_roi_coords_text.Text = $"ROI: ({left:F0},{top:F0})-({left + width:F0},{top + height:F0}) [{width:F0}x{height:F0}]";
        }

        private void roi_Draw_grid_background_()
        {
            // 기존 격자선만 제거하고 기준 마커와 선택 사각형은 유지한다.
            for ( int i = ui_roi_canvas.Children.Count - 1; i >= 0; i-- )
            {
                if ( ui_roi_canvas.Children[ i ] is Line line && Equals( line.Tag, "grid" ) )
                {
                    ui_roi_canvas.Children.RemoveAt( i );
                }
            }

            double width = ui_roi_canvas.ActualWidth;
            double height = ui_roi_canvas.ActualHeight;
            if ( width <= 0 || height <= 0 )
                return;

            Brush grid_brush = new SolidColorBrush( Color.FromArgb( 45, 148, 163, 184 ) );
            grid_brush.Freeze();

            const double step_px = 40.0;
            for ( double x = step_px; x < width; x += step_px )
            {
                var line = new Line
                {
                    X1 = x,
                    Y1 = 0,
                    X2 = x,
                    Y2 = height,
                    Stroke = grid_brush,
                    StrokeThickness = 1,
                    IsHitTestVisible = false,
                    Tag = "grid"
                };
                ui_roi_canvas.Children.Insert( 0, line );
            }

            for ( double y = step_px; y < height; y += step_px )
            {
                var line = new Line
                {
                    X1 = 0,
                    Y1 = y,
                    X2 = width,
                    Y2 = y,
                    Stroke = grid_brush,
                    StrokeThickness = 1,
                    IsHitTestVisible = false,
                    Tag = "grid"
                };
                ui_roi_canvas.Children.Insert( 0, line );
            }
        }

        private void sandbox_Populate_scroll_controls_()
        {
            my_resetting_flag = true;
            try
            {
                ui_preset_combobox.Items.Clear();
                ui_series_listbox.Items.Clear();

                for ( int i = 1; i <= SCROLL_TEST_ITEM_COUNT; i++ )
                {
                    ui_preset_combobox.Items.Add( $"Preset {i:D2} - Profile Option #{i:D2}" );
                    ui_series_listbox.Items.Add( $"Series {i:D2} - Phase {( i * 3 ) % 100:D2}% (Sample #{i:D2})" );
                }

                ui_preset_combobox.SelectedIndex = 0;
                my_selected_combo_text = ui_preset_combobox.SelectedItem?.ToString() ?? "Preset 01";
                my_selected_list_text = "(none)";
                sandbox_Update_selection_summary_();
            }
            finally
            {
                my_resetting_flag = false;
            }
        }

        private void on_preset_combobox_selection_changed_( object sender, SelectionChangedEventArgs e )
        {
            if ( my_resetting_flag )
                return;

            my_selected_combo_text = ui_preset_combobox.SelectedItem?.ToString() ?? "(none)";
            sandbox_Update_selection_summary_();
            sandbox_Set_status_( $"COMBO SELECTED (#{ui_preset_combobox.SelectedIndex + 1:D2})", Color.FromRgb( 96, 208, 255 ) );
            sandbox_Log_event_( $"ComboBoxChanged index={ui_preset_combobox.SelectedIndex} item='{my_selected_combo_text}'" );
        }

        private void on_series_listbox_selection_changed_( object sender, SelectionChangedEventArgs e )
        {
            if ( my_resetting_flag )
                return;

            my_selected_list_text = ui_series_listbox.SelectedItem?.ToString() ?? "(none)";
            sandbox_Update_selection_summary_();
            sandbox_Set_status_( $"LIST SELECTED (#{ui_series_listbox.SelectedIndex + 1:D2})", Color.FromRgb( 72, 224, 180 ) );
            sandbox_Log_event_( $"ListBoxSelected index={ui_series_listbox.SelectedIndex} item='{my_selected_list_text}'" );
        }

        private void on_series_listbox_double_click_( object sender, MouseButtonEventArgs e )
        {
            if ( ui_series_listbox.SelectedItem == null )
                return;

            my_list_double_click_count++;
            my_selected_list_text = ui_series_listbox.SelectedItem.ToString() ?? "(none)";
            sandbox_Update_selection_summary_();
            sandbox_Set_status_( $"LIST ACTIVATED (#{my_list_double_click_count})", Color.FromRgb( 255, 196, 77 ) );
            sandbox_Log_event_( $"ListBoxDoubleClick count={my_list_double_click_count} index={ui_series_listbox.SelectedIndex} item='{my_selected_list_text}'" );
        }

        private void sandbox_Update_selection_summary_()
        {
            string combo_short = my_selected_combo_text.Length > 14 ? my_selected_combo_text[ ..14 ] : my_selected_combo_text;
            string list_short = my_selected_list_text.Length > 14 ? my_selected_list_text[ ..14 ] : my_selected_list_text;
            ui_selection_summary_text.Text = $"Combo: {combo_short} | List: {list_short} | List DblClick: {my_list_double_click_count}";
        }

        private void sandbox_Update_sub_window_summary_()
        {
            ui_sub_window_result_text.Text = $"Sub Dialog Confirmed: {my_sub_dialog_confirmed_count} | Inspector Pings: {my_inspector_ping_count}";
        }

        private string sandbox_Build_state_summary_()
        {
            string roi_text = my_roi_rect_px.IsEmpty
                ? "none"
                : $"({my_roi_rect_px.Left:F0},{my_roi_rect_px.Top:F0})-({my_roi_rect_px.Right:F0},{my_roi_rect_px.Bottom:F0})";

            return $"SANDBOX_STATE left={my_left_click_count} double={my_double_click_count} right={my_right_click_count} " +
                   $"submitted='{my_last_submitted_text}' sub_confirmed={my_sub_dialog_confirmed_count} " +
                   $"sub_note='{my_last_sub_note_text}' inspector_pings={my_inspector_ping_count} " +
                   $"combo='{my_selected_combo_text}' list='{my_selected_list_text}' list_dbl={my_list_double_click_count} roi={roi_text}";
        }

        private void sandbox_Set_status_( string text, Color color )
        {
            var brush = new SolidColorBrush( color );
            brush.Freeze();
            ui_status_dot.Fill = brush;
            ui_status_banner_text.Text = text;
            ui_status_banner_text.Foreground = brush;
        }

        private void sandbox_Log_event_( string message )
        {
            string line = $"[{DateTime.Now:HH:mm:ss.fff}] {message}";
            my_event_log_list.Insert( 0, line );
            while ( my_event_log_list.Count > MAX_EVENT_LOG_COUNT )
            {
                my_event_log_list.RemoveAt( my_event_log_list.Count - 1 );
            }
            ui_event_count_text.Text = $"Events: {my_event_log_list.Count}";
        }

        private void oops_sandbox_error_( string stage, Exception ex )
        {
            sandbox_Set_status_( $"ERROR ({stage})", Color.FromRgb( 255, 107, 107 ) );
            sandbox_Log_event_( $"ERROR [{stage}] {ex.Message}" );
        }
    }
}

