using System;
using System.Drawing;
using System.Linq;
using System.Windows.Forms;

namespace FEBuilderGBA
{
    // Format of the FE8J Cavalier patch: the first bank remains a normal
    // battle palette, and the second is a separate table of raw 16-color rows.
    internal sealed class FE8JDualCavalierPalette
    {
        public const int ColorsPerBank = 16;
        const int BytesPerBank = ColorsPerBank * 2;
        const uint FirstOriginalAnimation = 0x34;
        const uint FirstDualAnimation = 0xCA;
        const uint AnimationCount = 6;
        const uint FirstPersonalPalette = 0x54;
        const uint PersonalPaletteCount = 5;
        const uint FactionCount = 4;
        const uint PaletteLoadHook = 0x05A81C;
        const uint SelectorHook = 0x05A78C;
        const uint ThumbLiteralJump = 0x47184B01;

        readonly ROM rom;
        readonly uint animationRecord;
        readonly uint riderPointer;
        readonly uint horseAddress;
        readonly int riderBankOffset;
        readonly byte[] riderData;
        readonly byte[] original;
        readonly byte[] colors;

        public bool HasPersonalHorse { get; private set; }
        public int Faction { get; private set; }
        public uint AnimationId { get; private set; }
        public bool HasChanges { get { return !colors.SequenceEqual(original); } }

        FE8JDualCavalierPalette(ROM rom, uint animationId, uint record, uint riderPointer, uint horseAddress,
            int faction, bool personalHorse, byte[] riderData)
        {
            this.rom = rom;
            AnimationId = animationId;
            animationRecord = record;
            this.riderPointer = riderPointer;
            this.horseAddress = horseAddress;
            riderBankOffset = faction * BytesPerBank;
            this.riderData = riderData;
            HasPersonalHorse = personalHorse;
            Faction = faction;
            original = new byte[BytesPerBank * 2];
            Array.Copy(riderData, riderBankOffset, original, 0, BytesPerBank);
            Array.Copy(rom.Data, (int)horseAddress, original, BytesPerBank, BytesPerBank);
            colors = (byte[])original.Clone();
        }

        public static bool SupportsAnimation(uint animationId)
        {
            uint dualId;
            uint record;
            uint table;
            return TryGetLayout(Program.ROM, animationId, out dualId, out record, out table);
        }

        public static FE8JDualCavalierPalette Open(uint animationId, uint personalPaletteId, int faction)
        {
            ROM rom = Program.ROM;
            uint dualId;
            uint record;
            uint horseTable;
            if (faction < 0 || faction >= FactionCount ||
                !TryGetLayout(rom, animationId, out dualId, out record, out horseTable))
            {
                return null;
            }

            uint riderPointer = record + 0x1C;
            if (personalPaletteId != 0)
            {
                uint unitTable;
                if (!TryReadPointer(rom, rom.RomInfo.image_unit_palette_pointer, out unitTable))
                {
                    return null;
                }
                if (personalPaletteId > byte.MaxValue)
                {
                    return null;
                }
                riderPointer = unitTable + (personalPaletteId - 1) * 16 + 12;
            }

            uint riderAddress;
            if (!TryReadPointer(rom, riderPointer, out riderAddress) ||
                rom.u8(riderAddress) != 0x10 || !Contains(rom, riderAddress, 4))
            {
                return null;
            }
            uint paletteSize = LZ77.getUncompressSize(rom.Data, riderAddress);
            if (paletteSize < (faction + 1) * BytesPerBank || paletteSize > 0x200)
            {
                return null;
            }
            byte[] riderData = LZ77.decompress(rom.Data, riderAddress);
            if (riderData.Length != paletteSize)
            {
                return null;
            }

            bool personalHorse = personalPaletteId >= FirstPersonalPalette &&
                personalPaletteId < FirstPersonalPalette + PersonalPaletteCount;
            uint horseRow = personalHorse ? FactionCount + personalPaletteId - FirstPersonalPalette : (uint)faction;
            return new FE8JDualCavalierPalette(rom, dualId, record, riderPointer,
                horseTable + horseRow * BytesPerBank, faction, personalHorse, riderData);
        }

        static bool TryGetLayout(ROM rom, uint animationId, out uint dualId, out uint record, out uint horseTable)
        {
            dualId = 0;
            record = 0;
            horseTable = 0;
            if (animationId >= FirstOriginalAnimation && animationId < FirstOriginalAnimation + AnimationCount)
            {
                dualId = FirstDualAnimation + animationId - FirstOriginalAnimation;
            }
            else if (animationId >= FirstDualAnimation && animationId < FirstDualAnimation + AnimationCount)
            {
                dualId = animationId;
            }

            // The two battle hooks distinguish this layout from vanilla FE8J
            // and from unrelated 32-color animation patches.
            if (dualId == 0 || rom == null || rom.RomInfo.version != 8 ||
                !Contains(rom, PaletteLoadHook, 12) || rom.u32(0xAC) != 0x4A384542 ||
                rom.u32(SelectorHook) != 0x47184B00 || rom.u32(PaletteLoadHook) != ThumbLiteralJump)
            {
                return false;
            }

            uint loader;
            if (!TryReadPointer(rom, PaletteLoadHook + 8, out loader) || (loader & 1) == 0)
            {
                return false;
            }
            loader--;
            if (!Contains(rom, loader, 0x6C) || rom.u32(loader) != 0xE0012300 ||
                rom.u32(loader + 4) != 0x23043420 || rom.u32(loader + 0x5C) != 0x0203E198 ||
                !TryReadPointer(rom, loader + 0x58, out horseTable) ||
                !Contains(rom, horseTable, (FactionCount + PersonalPaletteCount) * BytesPerBank))
            {
                return false;
            }

            uint animationTable;
            if (!TryReadPointer(rom, rom.RomInfo.image_battle_animelist_pointer, out animationTable))
            {
                return false;
            }
            record = animationTable + (dualId - 1) * 32;
            uint offset;
            return Contains(rom, record, 32) &&
                TryReadPointer(rom, record + 12, out offset) && Contains(rom, offset, 48) &&
                TryReadPointer(rom, record + 16, out offset) &&
                TryReadPointer(rom, record + 20, out offset) &&
                TryReadPointer(rom, record + 24, out offset) &&
                TryReadPointer(rom, record + 28, out offset);
        }

        static bool TryReadPointer(ROM rom, uint field, out uint offset)
        {
            offset = 0;
            if (!Contains(rom, field, 4))
            {
                return false;
            }
            uint pointer = rom.u32(field);
            if (!U.isPointer(pointer))
            {
                return false;
            }
            offset = U.toOffset(pointer);
            return Contains(rom, offset, 1);
        }

        static bool Contains(ROM rom, uint address, uint length)
        {
            return (ulong)address + length <= (ulong)rom.Data.Length;
        }

        public int CountFrames(uint section)
        {
            return ImageUtilOAM.CountBattleAnimeFrames(section, rom.u32(animationRecord + 12),
                rom.u32(animationRecord + 16));
        }

        public Bitmap Draw(uint section, uint frame, bool reverse = false)
        {
            return ImageUtilOAM.DrawBattleAnime(section, frame, rom.u32(animationRecord + 12),
                rom.u32(animationRecord + 16), rom.u32(animationRecord + (reverse ? 24u : 20u)), colors);
        }

        public Color GetColor(int index)
        {
            return ImageUtil.GBARGBToColor(U.u16(colors, (uint)index * 2));
        }

        public void SetColor(int index, Color color)
        {
            uint offset = (uint)index * 2;
            uint data = (U.u16(colors, offset) & 0x8000) | ImageUtil.ColorToGBARGB(color);
            U.write_u16(colors, offset, data);
        }

        public bool Write(Form owner)
        {
            if (!HasChanges || rom != Program.ROM)
            {
                return false;
            }

            Undo.UndoData undo = Program.Undo.NewUndoData(owner, "Dual Cavalier palette");
            bool riderChanged = !colors.Take(BytesPerBank).SequenceEqual(original.Take(BytesPerBank));
            if (riderChanged)
            {
                byte[] updated = (byte[])riderData.Clone();
                Array.Copy(colors, 0, updated, riderBankOffset, BytesPerBank);
                byte[] compressed = LZ77.compress(updated);
                uint address = rom.p32(riderPointer);

                // Stock and battle-only animations initially share their rider
                // palette. Repoint just this entry if other records still use it.
                if (compressed.Length <= LZ77.getCompressedSize(rom.Data, address) &&
                    U.GrepPointerAll(rom.Data, U.toPointer(address)).Count == 1)
                {
                    rom.write_range(address, compressed, undo);
                }
                else
                {
                    uint allocated = InputFormRef.AppendBinaryData(compressed, undo);
                    if (allocated == U.NOT_FOUND)
                    {
                        return false;
                    }
                    rom.write_p32(riderPointer, allocated, undo);
                }
            }

            if (!colors.Skip(BytesPerBank).SequenceEqual(original.Skip(BytesPerBank)))
            {
                byte[] horse = new byte[BytesPerBank];
                Array.Copy(colors, BytesPerBank, horse, 0, BytesPerBank);
                rom.write_range(horseAddress, horse, undo);
            }

            Program.Undo.Push(undo);
            return true;
        }
    }
}
