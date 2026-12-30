using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Windows.Forms;

namespace FEBuilderGBA
{
    internal sealed class DualCavalierPaletteForm : Form
    {
        public const string EditorTitle = "騎手と馬のパレット";

        readonly FE8JDualCavalierPalette palette;
        readonly InterpolatedPictureBox preview;
        readonly ComboBox poses;
        readonly NumericUpDown frameNumber;
        readonly Button writeButton;
        readonly Button[] swatches = new Button[FE8JDualCavalierPalette.ColorsPerBank * 2];
        readonly int[] sections = { 8, 0, 2, 6 };
        Bitmap frame;

        public DualCavalierPaletteForm(FE8JDualCavalierPalette palette)
        {
            this.palette = palette;
            Text = R._(EditorTitle);
            StartPosition = FormStartPosition.CenterParent;
            AutoScaleMode = AutoScaleMode.Font;
            ClientSize = new Size(688, 464);
            MinimumSize = new Size(704, 500);
            ShowInTaskbar = false;
            MinimizeBox = false;

            var layout = new TableLayoutPanel
            {
                Dock = DockStyle.Fill,
                Padding = new Padding(12),
                ColumnCount = 1,
                RowCount = 5
            };
            layout.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 36));
            layout.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 58));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 58));
            layout.RowStyles.Add(new RowStyle(SizeType.Absolute, 38));
            Controls.Add(layout);

            var filters = new FlowLayoutPanel { Dock = DockStyle.Fill, WrapContents = false };
            poses = new ComboBox { DropDownStyle = ComboBoxStyle.DropDownList, Width = 136 };
            poses.Items.AddRange(new object[] { R._("待機"), R._("通常攻撃"), R._("必殺"), R._("回避") });
            poses.SelectedIndex = 0;
            frameNumber = new NumericUpDown { Maximum = 0, Width = 62, Enabled = false };
            filters.Controls.Add(new Label { Text = R._("モーション"), AutoSize = true, Padding = new Padding(0, 6, 0, 0) });
            filters.Controls.Add(poses);
            filters.Controls.Add(new Label { Text = R._("表示フレーム"), AutoSize = true, Padding = new Padding(12, 6, 0, 0) });
            filters.Controls.Add(frameNumber);
            string[] factions = { "自軍", "敵軍", "友軍", "グレー" };
            filters.Controls.Add(new Label
            {
                Text = R._(factions[palette.Faction]) + "  /  " + U.To0xHexString(palette.AnimationId),
                AutoSize = true,
                Padding = new Padding(12, 6, 0, 0)
            });
            layout.Controls.Add(filters, 0, 0);

            preview = new InterpolatedPictureBox
            {
                Dock = DockStyle.Fill,
                SizeMode = PictureBoxSizeMode.Zoom,
                Interpolation = InterpolationMode.NearestNeighbor,
                BorderStyle = BorderStyle.FixedSingle,
                BackColor = Color.FromArgb(235, 237, 239)
            };
            layout.Controls.Add(preview, 0, 1);
            layout.Controls.Add(CreateBank(R._("騎手"), 0), 0, 2);
            string horseLabel = palette.HasPersonalHorse ? R._("馬（個別）") : R._("馬（陣営共通）");
            layout.Controls.Add(CreateBank(horseLabel, FE8JDualCavalierPalette.ColorsPerBank), 0, 3);

            var footer = new FlowLayoutPanel
            {
                Dock = DockStyle.Fill,
                FlowDirection = FlowDirection.RightToLeft,
                WrapContents = false
            };
            var cancel = new Button { Text = R._("キャンセル"), DialogResult = DialogResult.Cancel, AutoSize = true };
            writeButton = new Button { Text = R._("パレットを書き込む"), AutoSize = true, Enabled = false };
            writeButton.Click += WritePalette;
            footer.Controls.Add(cancel);
            footer.Controls.Add(writeButton);
            layout.Controls.Add(footer, 0, 4);
            AcceptButton = writeButton;
            CancelButton = cancel;

            poses.SelectedIndexChanged += (sender, args) => SelectPose();
            frameNumber.ValueChanged += (sender, args) => DrawFrame();
            SelectPose();
        }

        Control CreateBank(string title, int firstColor)
        {
            var bank = new TableLayoutPanel { ColumnCount = 1, RowCount = 2, Dock = DockStyle.Fill };
            bank.RowStyles.Add(new RowStyle(SizeType.Percent, 38));
            bank.RowStyles.Add(new RowStyle(SizeType.Percent, 62));
            bank.Controls.Add(new Label { Text = title, Dock = DockStyle.Fill, TextAlign = ContentAlignment.MiddleLeft }, 0, 0);
            var row = new TableLayoutPanel
            {
                ColumnCount = FE8JDualCavalierPalette.ColorsPerBank,
                RowCount = 1,
                Dock = DockStyle.Fill
            };
            for (int i = 0; i < FE8JDualCavalierPalette.ColorsPerBank; i++)
            {
                int index = firstColor + i;
                row.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100f / FE8JDualCavalierPalette.ColorsPerBank));
                var swatch = new Button
                {
                    Text = i.ToString("X"),
                    AccessibleName = title + " " + i.ToString("X"),
                    Margin = new Padding(1),
                    Dock = DockStyle.Fill,
                    FlatStyle = FlatStyle.Flat,
                    UseVisualStyleBackColor = false,
                    Enabled = i != 0
                };
                swatch.Click += (sender, args) => EditColor(index);
                row.Controls.Add(swatch, i, 0);
                swatches[index] = swatch;
                RefreshSwatch(index);
            }

            bank.Controls.Add(row, 0, 1);
            return bank;
        }

        void SelectPose()
        {
            int lastFrame = Math.Max(0, palette.CountFrames((uint)sections[poses.SelectedIndex]) - 1);
            frameNumber.Value = 0;
            frameNumber.Maximum = lastFrame;
            frameNumber.Enabled = lastFrame > 0;
            DrawFrame();
        }

        void DrawFrame()
        {
            Bitmap previous = frame;
            using (Bitmap fullFrame = palette.Draw((uint)sections[poses.SelectedIndex], (uint)frameNumber.Value))
            {
                // Idle can show the battler closer; the other poses need room for weapons.
                Rectangle area = poses.SelectedIndex == 0
                    ? new Rectangle(100, 44, 98, 80) : new Rectangle(52, 4, 184, 124);
                frame = ImageUtil.Blank(area.Width, area.Height, fullFrame);
                ImageUtil.BitBlt(frame, 0, 0, area.Width, area.Height, fullFrame, area.X, area.Y);

                var entries = frame.Palette;
                entries.Entries[0] = preview.BackColor;
                frame.Palette = entries;
            }
            preview.Image = frame;
            if (previous != null)
            {
                previous.Dispose();
            }
        }

        void EditColor(int index)
        {
            Color before = palette.GetColor(index);
            FormWindowState previousState = WindowState;
            Point previousLocation = previousState == FormWindowState.Normal ? Location : RestoreBounds.Location;
            using (var picker = new PaletteColorPickerForm(index % FE8JDualCavalierPalette.ColorsPerBank + 1, before))
            {
                picker.StartPosition = FormStartPosition.Manual;
                picker.Load += (sender, args) =>
                {
                    Rectangle work = Screen.FromControl(this).WorkingArea;
                    if (WindowState == FormWindowState.Maximized)
                    {
                        WindowState = FormWindowState.Normal;
                    }
                    Point editorLocation;
                    picker.Location = PlaceColorPicker(Bounds, GetPreviewImageBounds(), picker.Size, work, out editorLocation);
                    Location = editorLocation;
                };
                picker.PreviewChanged += color => ApplyColor(index, color);
                DialogResult result;
                try
                {
                    result = picker.ShowDialog(this);
                }
                finally
                {
                    Location = previousLocation;
                    WindowState = previousState;
                }
                ApplyColor(index, result == DialogResult.OK ? picker.SelectedColor : before);
            }
        }

        Rectangle GetPreviewImageBounds()
        {
            Rectangle area = preview.RectangleToScreen(preview.ClientRectangle);
            double scale = Math.Min((double)area.Width / frame.Width, (double)area.Height / frame.Height);
            int width = (int)Math.Ceiling(frame.Width * scale);
            int height = (int)Math.Ceiling(frame.Height * scale);
            return new Rectangle(area.Left + (area.Width - width) / 2, area.Top + (area.Height - height) / 2, width, height);
        }

        internal static Point PlaceColorPicker(Rectangle editor, Rectangle image, Size picker, Rectangle work,
            out Point editorLocation)
        {
            int alignedX = FitStart(editor.Left, picker.Width, work.Left, work.Right);
            int alignedY = FitStart(editor.Top, picker.Height, work.Top, work.Bottom);
            // Try to keep the whole editor visible before allowing overlap outside the image.
            foreach (Rectangle area in new[] { editor, image })
            {
                int shift;
                int pickerStart;
                if (TryPlaceBeside(area.Left, area.Width, picker.Width, work.Left, work.Right, out shift, out pickerStart))
                {
                    editorLocation = new Point(editor.Left + shift, editor.Top);
                    return new Point(pickerStart, alignedY);
                }
                if (TryPlaceBeside(area.Top, area.Height, picker.Height, work.Top, work.Bottom, out shift, out pickerStart))
                {
                    editorLocation = new Point(editor.Left, editor.Top + shift);
                    return new Point(alignedX, pickerStart);
                }
            }

            // On a very small work area, leave as much of the image exposed as possible.
            editorLocation = editor.Location;
            Point best = work.Location;
            int bestOverlap = int.MaxValue;
            foreach (int x in new[] { work.Left, Math.Max(work.Left, work.Right - picker.Width) })
            {
                foreach (int y in new[] { work.Top, Math.Max(work.Top, work.Bottom - picker.Height) })
                {
                    Rectangle overlap = Rectangle.Intersect(image, new Rectangle(new Point(x, y), picker));
                    int pixels = overlap.Width * overlap.Height;
                    if (pixels < bestOverlap)
                    {
                        best = new Point(x, y);
                        bestOverlap = pixels;
                    }
                }
            }
            return best;
        }

        static bool TryPlaceBeside(int start, int size, int pickerSize, int first, int last,
            out int editorShift, out int pickerStart)
        {
            const int gap = 8;
            editorShift = 0;
            pickerStart = 0;
            if (size + pickerSize + gap > last - first)
            {
                return false;
            }

            int after = FitStart(start, size + gap + pickerSize, first, last);
            int before = FitStart(start, size, first + pickerSize + gap, last);
            if (Math.Abs(after - start) <= Math.Abs(before - start))
            {
                editorShift = after - start;
                pickerStart = after + size + gap;
            }
            else
            {
                editorShift = before - start;
                pickerStart = before - pickerSize - gap;
            }
            return true;
        }

        static int FitStart(int preferred, int size, int first, int last)
        {
            return Math.Max(first, Math.Min(preferred, last - size));
        }

        void ApplyColor(int index, Color color)
        {
            palette.SetColor(index, color);
            RefreshSwatch(index);
            var entries = frame.Palette;
            entries.Entries[index] = palette.GetColor(index);
            frame.Palette = entries;
            preview.Invalidate();
            writeButton.Enabled = palette.HasChanges;
        }

        void RefreshSwatch(int index)
        {
            Color color = palette.GetColor(index);
            swatches[index].BackColor = color;
            swatches[index].ForeColor = color.GetBrightness() < 0.45 ? Color.White : Color.Black;
        }

        void WritePalette(object sender, EventArgs e)
        {
            if (palette.Write(this))
            {
                DialogResult = DialogResult.OK;
            }
        }

        protected override void Dispose(bool disposing)
        {
            if (disposing && frame != null)
            {
                preview.Image = null;
                frame.Dispose();
                frame = null;
            }
            base.Dispose(disposing);
        }
    }
}
