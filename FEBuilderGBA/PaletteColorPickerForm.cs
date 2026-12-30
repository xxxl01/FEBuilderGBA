using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Globalization;
using System.Runtime.InteropServices;
using System.Windows.Forms;

namespace FEBuilderGBA
{
    internal sealed class PaletteColorPickerForm : Form
    {
        const int ChannelMaximum = 31;
        const int LightnessMaximum = ChannelMaximum * 2;
        readonly ColorPlane Plane;
        readonly TrackBar Lightness;
        readonly Panel LightnessGradient;
        readonly Label LightnessValue;
        readonly Label PreviewSwatch;
        readonly TextBox HexInput;
        readonly Label HexError;
        bool SynchronizingColor;

        public event Action<Color> PreviewChanged;

        public PaletteColorPickerForm(int paletteNumber, Color original)
        {
            Text = R._("パレット色 {0}", paletteNumber);
            Font = SystemFonts.MessageBoxFont;
            AutoScaleMode = AutoScaleMode.Dpi;
            AutoScaleDimensions = new SizeF(96, 96);
            ClientSize = new Size(430, 418);
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;
            ShowInTaskbar = false;
            BackColor = SystemColors.Window;
            Padding = new Padding(16, 12, 16, 12);

            TableLayoutPanel layout = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 1, RowCount = 7 };
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 23));
            layout.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 27));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 36));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 38));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 61));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 39));
            Controls.Add(layout);

            string planeDescription = R._("左右に色相、上下に彩度");
            layout.Controls.Add(new Label { Text = planeDescription, Dock = DockStyle.Fill, Margin = Padding.Empty }, 0, 0);

            Plane = new ColorPlane
            {
                Name = "PaletteColorPlane",
                AccessibleName = planeDescription,
                Dock = DockStyle.Fill,
                Margin = new Padding(0, 0, 0, 8),
            };
            layout.Controls.Add(Plane, 0, 1);

            Panel lightnessHeading = new Panel { Dock = DockStyle.Fill, Margin = Padding.Empty };
            LightnessValue = new Label { Dock = DockStyle.Right, Width = 52, TextAlign = ContentAlignment.MiddleRight };
            string lightnessName = R._("明るさ（黒～白）");
            lightnessHeading.Controls.Add(new Label { Text = lightnessName, Dock = DockStyle.Fill, TextAlign = ContentAlignment.MiddleLeft });
            lightnessHeading.Controls.Add(LightnessValue);
            layout.Controls.Add(lightnessHeading, 0, 2);

            Panel lightnessRow = new Panel { Dock = DockStyle.Fill, Margin = new Padding(0, 0, 0, 7) };
            Lightness = new TrackBar
            {
                Name = "PaletteLightness",
                AccessibleName = lightnessName,
                Dock = DockStyle.Fill,
                AutoSize = false,
                Maximum = LightnessMaximum,
                TickStyle = TickStyle.None,
                SmallChange = 1,
                LargeChange = 6,
                BackColor = SystemColors.Window,
            };
            LightnessGradient = new Panel { Dock = DockStyle.Bottom, Height = 5, Cursor = Cursors.Hand };
            LightnessGradient.Paint += PaintLightnessGradient;
            LightnessGradient.MouseDown += PickLightness;
            LightnessGradient.MouseMove += PickLightness;
            lightnessRow.Controls.Add(Lightness);
            lightnessRow.Controls.Add(LightnessGradient);
            layout.Controls.Add(lightnessRow, 0, 3);

            TableLayoutPanel colorInputs = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 4, RowCount = 1, Margin = Padding.Empty };
            colorInputs.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 37));
            colorInputs.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 102));
            colorInputs.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            colorInputs.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 118));
            colorInputs.Controls.Add(new Label { Text = "HEX", Dock = DockStyle.Fill, Margin = Padding.Empty, TextAlign = ContentAlignment.MiddleLeft }, 0, 0);
            HexInput = new TextBox { Name = "PaletteHexColor", AccessibleName = R._("16進カラーコード"), Anchor = AnchorStyles.Left | AnchorStyles.Right, Margin = Padding.Empty };
            HexError = new Label { Text = R._("#RRGGBB を入力"), ForeColor = Color.Firebrick, Dock = DockStyle.Fill, AutoEllipsis = true, TextAlign = ContentAlignment.MiddleLeft, Visible = false };
            Button screenPick = new Button { Name = "PaletteScreenPick", Text = R._("画面から色を選択"), Anchor = AnchorStyles.Left | AnchorStyles.Right, Margin = Padding.Empty, Height = 28 };
            colorInputs.Controls.Add(HexInput, 1, 0);
            colorInputs.Controls.Add(HexError, 2, 0);
            colorInputs.Controls.Add(screenPick, 3, 0);
            layout.Controls.Add(colorInputs, 0, 4);

            TableLayoutPanel comparison = new TableLayoutPanel { Dock = DockStyle.Fill, ColumnCount = 2, RowCount = 2, Margin = new Padding(0, 2, 0, 5) };
            comparison.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 50));
            comparison.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 50));
            comparison.RowStyles.Add(new RowStyle(SizeType.Absolute, 20));
            comparison.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
            comparison.Controls.Add(new Label { Text = R._("元の色"), Dock = DockStyle.Fill, Margin = Padding.Empty }, 0, 0);
            comparison.Controls.Add(new Label { Text = R._("プレビュー色"), Dock = DockStyle.Fill, Margin = new Padding(5, 0, 0, 0) }, 1, 0);
            Label originalSwatch = NewSwatch(new Padding(0, 0, 5, 0));
            PreviewSwatch = NewSwatch(new Padding(5, 0, 0, 0));
            SetSwatch(originalSwatch, original);
            comparison.Controls.Add(originalSwatch, 0, 1);
            comparison.Controls.Add(PreviewSwatch, 1, 1);
            layout.Controls.Add(comparison, 0, 5);

            FlowLayoutPanel buttons = new FlowLayoutPanel { Dock = DockStyle.Fill, FlowDirection = FlowDirection.RightToLeft, Margin = new Padding(0, 5, 0, 0) };
            Button cancel = new Button { Text = R._("キャンセル"), DialogResult = DialogResult.Cancel, Size = new Size(88, 28) };
            Button ok = new Button { Text = "OK", Size = new Size(88, 28) };
            buttons.Controls.Add(cancel);
            buttons.Controls.Add(ok);
            layout.Controls.Add(buttons, 0, 6);
            AcceptButton = ok;
            CancelButton = cancel;

            Plane.SelectionChanged += () =>
            {
                if (Plane.Saturation > 0 && (Lightness.Value == Lightness.Minimum || Lightness.Value == Lightness.Maximum))
                {
                    Lightness.Value = ChannelMaximum;
                }
                UpdatePreview();
            };
            Lightness.ValueChanged += (sender, e) => UpdatePreview();
            HexInput.TextChanged += (sender, e) => ApplyHexInput(allowShort: false);
            HexInput.Leave += (sender, e) => ApplyHexInput(allowShort: true);
            screenPick.Click += PickScreenColor;
            ok.Click += (sender, e) =>
            {
                if (ApplyHexInput(allowShort: true))
                {
                    DialogResult = DialogResult.OK;
                }
                else
                {
                    HexError.Visible = true;
                    HexInput.Focus();
                    HexInput.SelectAll();
                }
            };
            SetColor(original, updateHex: true);
        }

        public Color SelectedColor
        {
            get { return PaletteColor(Plane.Hue, Plane.Saturation, Lightness.Value / (double)LightnessMaximum); }
        }

        static Color PaletteColor(double hue, double saturation, double lightness)
        {
            double chroma = (1 - Math.Abs(2 * lightness - 1)) * saturation;
            double offset = lightness - chroma / 2;
            double sector = hue / 60;
            double red = chroma * Math.Max(0, Math.Min(1, Math.Abs(sector - 3) - 1));
            double green = chroma * Math.Max(0, Math.Min(1, 2 - Math.Abs(sector - 2)));
            double blue = chroma * Math.Max(0, Math.Min(1, 2 - Math.Abs(sector - 4)));
            return Color.FromArgb(
                (int)Math.Round((red + offset) * ChannelMaximum) << 3,
                (int)Math.Round((green + offset) * ChannelMaximum) << 3,
                (int)Math.Round((blue + offset) * ChannelMaximum) << 3);
        }

        void SetColor(Color color, bool updateHex)
        {
            Color quantized = QuantizeColor(color);
            int high = Math.Max(quantized.R, Math.Max(quantized.G, quantized.B)) >> 3;
            int low = Math.Min(quantized.R, Math.Min(quantized.G, quantized.B)) >> 3;
            int lightness = high + low;
            double saturation = high == low ? 0 : (high - low) / (double)(ChannelMaximum - Math.Abs(lightness - ChannelMaximum));
            SynchronizingColor = true;
            Plane.SetSelection(quantized.GetHue(), saturation);
            Lightness.Value = lightness;
            SynchronizingColor = false;
            UpdatePreview(updateHex);
        }

        bool ApplyHexInput(bool allowShort)
        {
            if (SynchronizingColor)
            {
                return false;
            }
            HexError.Visible = false;
            Color color;
            if (!TryParseHex(HexInput.Text, allowShort, out color))
            {
                return false;
            }
            if (QuantizeColor(color).ToArgb() != SelectedColor.ToArgb())
            {
                SetColor(color, updateHex: false);
            }
            return true;
        }

        static Color QuantizeColor(Color color)
        {
            return Color.FromArgb(color.R & 0xF8, color.G & 0xF8, color.B & 0xF8);
        }

        static bool TryParseHex(string text, bool allowShort, out Color color)
        {
            color = Color.Empty;
            text = text.Trim();
            if (text.StartsWith("#", StringComparison.Ordinal))
            {
                text = text.Substring(1);
            }
            else if (text.StartsWith("0x", StringComparison.OrdinalIgnoreCase))
            {
                text = text.Substring(2);
            }
            bool shortCode = allowShort && text.Length == 3;
            int value;
            if ((!shortCode && text.Length != 6) || !int.TryParse(text, NumberStyles.AllowHexSpecifier, CultureInfo.InvariantCulture, out value))
            {
                return false;
            }
            if (shortCode)
            {
                color = Color.FromArgb((value >> 8) * 17, ((value >> 4) & 0xF) * 17, (value & 0xF) * 17);
            }
            else
            {
                color = Color.FromArgb(255, Color.FromArgb(value));
            }
            return true;
        }

        void PickScreenColor(object sender, EventArgs e)
        {
            try
            {
                Rectangle desktop = SystemInformation.VirtualScreen;
                using (Bitmap screenshot = new Bitmap(desktop.Width, desktop.Height, PixelFormat.Format32bppRgb))
                {
                    using (Graphics capture = Graphics.FromImage(screenshot))
                    {
                        capture.CopyFromScreen(desktop.Location, Point.Empty, desktop.Size, CopyPixelOperation.SourceCopy);
                    }
                    using (ScreenColorPicker picker = new ScreenColorPicker(screenshot, desktop.Location))
                    {
                        if (picker.ShowDialog(this) == DialogResult.OK)
                        {
                            SetColor(picker.Selection, updateHex: true);
                        }
                    }
                }
            }
            catch (ExternalException error)
            {
                Log.Error(error.ToString());
                R.ShowStopError("画面から色を取得できませんでした。");
            }
        }

        void UpdatePreview(bool updateHex = true)
        {
            if (SynchronizingColor)
            {
                return;
            }
            Color color = SelectedColor;
            bool changed = PreviewSwatch.BackColor.ToArgb() != color.ToArgb();
            SetSwatch(PreviewSwatch, color);
            LightnessValue.Text = (Lightness.Value / (double)LightnessMaximum).ToString("P0");
            LightnessGradient.Invalidate();
            if (updateHex)
            {
                SynchronizingColor = true;
                HexInput.Text = FormatHex(color);
                SynchronizingColor = false;
                HexError.Visible = false;
            }
            if (changed && PreviewChanged != null)
            {
                PreviewChanged(color);
            }
        }

        static Label NewSwatch(Padding margin)
        {
            return new Label { Dock = DockStyle.Fill, BorderStyle = BorderStyle.FixedSingle, Margin = margin, TextAlign = ContentAlignment.MiddleCenter };
        }

        static void SetSwatch(Label swatch, Color color)
        {
            swatch.BackColor = color;
            swatch.ForeColor = color.R * 299 + color.G * 587 + color.B * 114 >= 145000 ? Color.Black : Color.White;
            swatch.Text = FormatHex(color);
        }

        static string FormatHex(Color color)
        {
            return string.Format("#{0:X2}{1:X2}{2:X2}", color.R, color.G, color.B);
        }

        void PickLightness(object sender, MouseEventArgs e)
        {
            if (e.Button == MouseButtons.Left && LightnessGradient.Width > 1)
            {
                Lightness.Value = (int)Math.Round(LightnessMaximum * Math.Max(0, Math.Min(1, e.X / (double)(LightnessGradient.Width - 1))));
            }
        }

        void PaintLightnessGradient(object sender, PaintEventArgs e)
        {
            Rectangle bounds = LightnessGradient.ClientRectangle;
            if (bounds.Width <= 0 || bounds.Height <= 0)
            {
                return;
            }
            Color white = Color.FromArgb(248, 248, 248);
            using (LinearGradientBrush brush = new LinearGradientBrush(bounds, Color.Black, white, LinearGradientMode.Horizontal))
            {
                brush.InterpolationColors = new ColorBlend
                {
                    Colors = new Color[] { Color.Black, PaletteColor(Plane.Hue, Plane.Saturation, 0.5), white },
                    Positions = new float[] { 0, 0.5f, 1 },
                };
                e.Graphics.FillRectangle(brush, bounds);
            }
        }

        sealed class ScreenColorPicker : Form
        {
            readonly Bitmap Screenshot;
            public Color Selection { get; private set; }

            public ScreenColorPicker(Bitmap screenshot, Point desktopOrigin)
            {
                Screenshot = screenshot;
                AutoScaleMode = AutoScaleMode.None;
                FormBorderStyle = FormBorderStyle.None;
                ShowInTaskbar = false;
                TopMost = true;
                StartPosition = FormStartPosition.Manual;
                Bounds = new Rectangle(desktopOrigin, screenshot.Size);
                Cursor = Cursors.Cross;
                SetStyle(ControlStyles.Opaque, true);
            }

            protected override void OnPaint(PaintEventArgs e)
            {
                e.Graphics.DrawImageUnscaled(Screenshot, Point.Empty);
            }

            protected override void OnMouseUp(MouseEventArgs e)
            {
                base.OnMouseUp(e);
                if (e.Button == MouseButtons.Right)
                {
                    DialogResult = DialogResult.Cancel;
                }
                else if (e.Button == MouseButtons.Left && new Rectangle(Point.Empty, Screenshot.Size).Contains(e.Location))
                {
                    Selection = Screenshot.GetPixel(e.X, e.Y);
                    DialogResult = DialogResult.OK;
                }
            }

            protected override bool ProcessDialogKey(Keys keyData)
            {
                if (keyData == Keys.Escape)
                {
                    DialogResult = DialogResult.Cancel;
                    return true;
                }
                return base.ProcessDialogKey(keyData);
            }
        }

        sealed class ColorPlane : Control
        {
            public double Hue { get; private set; }
            public double Saturation { get; private set; }
            public event Action SelectionChanged;

            public ColorPlane()
            {
                Cursor = Cursors.Cross;
                TabStop = true;
                SetStyle(ControlStyles.ResizeRedraw | ControlStyles.Selectable | ControlStyles.OptimizedDoubleBuffer, true);
                GotFocus += (sender, e) => Invalidate();
                LostFocus += (sender, e) => Invalidate();
            }

            protected override void OnPaint(PaintEventArgs e)
            {
                base.OnPaint(e);
                Rectangle bounds = ClientRectangle;
                if (bounds.Width < 2 || bounds.Height < 2)
                {
                    return;
                }
                using (LinearGradientBrush hueBrush = new LinearGradientBrush(bounds, Color.Red, Color.Red, LinearGradientMode.Horizontal))
                using (LinearGradientBrush grayBrush = new LinearGradientBrush(bounds, Color.FromArgb(0, 128, 128, 128), Color.Gray, LinearGradientMode.Vertical))
                {
                    hueBrush.InterpolationColors = new ColorBlend
                    {
                        Colors = new Color[] { Color.Red, Color.Yellow, Color.Lime, Color.Cyan, Color.Blue, Color.Magenta, Color.Red },
                        Positions = new float[] { 0, 1f / 6, 2f / 6, 0.5f, 4f / 6, 5f / 6, 1 },
                    };
                    e.Graphics.FillRectangle(hueBrush, bounds);
                    e.Graphics.FillRectangle(grayBrush, bounds);
                }

                float diameter = 12 * e.Graphics.DpiX / 96;
                float radius = diameter / 2;
                float x = (float)(Hue / 360 * (bounds.Width - 1));
                float y = (float)((1 - Saturation) * (bounds.Height - 1));
                x = Math.Max(radius, Math.Min(x, bounds.Width - radius - 1));
                y = Math.Max(radius, Math.Min(y, bounds.Height - radius - 1));
                e.Graphics.SmoothingMode = SmoothingMode.AntiAlias;
                using (Pen shadow = new Pen(Color.Black, 3))
                using (Pen ring = new Pen(Color.White, 1.5f))
                {
                    e.Graphics.DrawEllipse(shadow, x - radius, y - radius, diameter, diameter);
                    e.Graphics.DrawEllipse(ring, x - radius, y - radius, diameter, diameter);
                }
                if (Focused && ShowFocusCues)
                {
                    bounds.Inflate(-2, -2);
                    ControlPaint.DrawFocusRectangle(e.Graphics, bounds);
                }
            }

            protected override void OnMouseDown(MouseEventArgs e)
            {
                base.OnMouseDown(e);
                if (e.Button == MouseButtons.Left)
                {
                    Focus();
                    Capture = true;
                    SelectAt(e.Location);
                }
            }

            protected override void OnMouseMove(MouseEventArgs e)
            {
                base.OnMouseMove(e);
                if (Capture && e.Button == MouseButtons.Left)
                {
                    SelectAt(e.Location);
                }
            }

            protected override void OnMouseUp(MouseEventArgs e)
            {
                base.OnMouseUp(e);
                if (e.Button == MouseButtons.Left && Capture)
                {
                    SelectAt(e.Location);
                    Capture = false;
                }
            }

            void SelectAt(Point location)
            {
                SelectColor(360.0 * location.X / Math.Max(1, Width - 1), 1 - location.Y / (double)Math.Max(1, Height - 1));
            }

            void SelectColor(double hue, double saturation)
            {
                SetSelection(hue, saturation);
                if (SelectionChanged != null)
                {
                    SelectionChanged();
                }
            }

            public void SetSelection(double hue, double saturation)
            {
                Hue = Math.Max(0, Math.Min(360, hue));
                Saturation = Math.Max(0, Math.Min(1, saturation));
                Invalidate();
            }

            protected override bool IsInputKey(Keys keyData)
            {
                Keys key = keyData & Keys.KeyCode;
                return (key >= Keys.Left && key <= Keys.Down) || base.IsInputKey(keyData);
            }

            protected override void OnKeyDown(KeyEventArgs e)
            {
                double step = e.Shift ? 5 : 1;
                switch (e.KeyCode)
                {
                    case Keys.Left: SelectColor(Hue - step * 2, Saturation); break;
                    case Keys.Right: SelectColor(Hue + step * 2, Saturation); break;
                    case Keys.Up: SelectColor(Hue, Saturation + step * 0.02); break;
                    case Keys.Down: SelectColor(Hue, Saturation - step * 0.02); break;
                    default: base.OnKeyDown(e); return;
                }
                e.Handled = true;
            }
        }
    }
}
