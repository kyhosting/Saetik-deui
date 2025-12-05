# KIFZL DEV BOT - Pyrogram v2

## Overview

Bot Telegram premium berbasis Pyrogram v2 dengan SQLite database lokal. Bot ini adalah clone dari bot lama dengan enhanced infrastructure menggunakan Pyrogram async framework.

## Project Structure

```
/
├── bot.py                      # Main entry point
├── config.py                   # Configuration
├── requirements.txt            # Python dependencies
├── db/                         # SQLite database directory
│   └── data.db                 # SQLite database file
├── core/                       # Core modules
│   ├── database.py             # SQLite connection & models
│   ├── security.py             # AES-256 encryption
│   ├── logger.py               # Logging system
│   ├── error_handler.py        # Error handling
│   └── background_tasks.py     # Auto tasks
├── handlers/                   # Command handlers
│   ├── start.py                # /start command
│   ├── menu.py                 # Menu system
│   ├── verify.py               # Group verification
│   ├── owner.py                # Owner panel
│   ├── redeem.py               # Redeem system
│   └── file_commands/          # File processing features
│       ├── buat_admin_navy.py  # 3 Mode (A, B, C)
│       ├── split_file.py       # 6 Steps
│       ├── gabung_file.py      # Auto detection TXT/VCF
│       ├── msg_to_txt.py       # Converter
│       ├── txt_to_vcf.py       # Converter
│       ├── vcf_to_txt.py       # Converter
│       ├── xlsx_to_vcf.py      # Converter
│       ├── rapikan_txt.py      # Text cleaning
│       ├── hitung_kontak.py    # Count contacts
│       └── cek_nama_kontak.py  # Check names
├── utils/                      # Utilities
│   ├── keyboards.py            # Reply keyboard layouts
│   ├── messages.py             # Template messages
│   ├── file_utils.py           # File processing utilities
│   ├── vcf_utils.py            # VCF processing
│   └── session_manager.py      # Session management
├── tmp/                        # Temporary files (auto delete)
└── logs/                       # Log files
```

## Features

### Role System
- **REGULER**: Limited access (10 daily operations)
- **VIP**: Full access (50 daily operations)
- **VVIP**: Premium access (100 daily operations)
- **OWNER**: Unlimited access + management

### File Processing Tools
1. **MSG → TXT**: Convert messages to text file
2. **TXT → VCF**: Convert text to VCF contacts
3. **VCF → TXT**: Extract numbers from VCF
4. **XLS → VCF**: Convert Excel to VCF
5. **RAPIKAN TXT**: Clean and format text files
6. **GABUNG FILE**: Merge multiple files
7. **SPLIT FILE**: Split files (6-step process)
8. **HITUNG KONTAK**: Count contacts
9. **CEK NAMA**: Check contact names
10. **CREATE ADMIN/NAVY**: Create admin & navy contacts (3 modes)

### Systems
- **Redeem System**: VIP/VVIP code redemption
- **Owner Panel**: User management, statistics, code generation
- **Group Verification**: Required group membership
- **Background Tasks**: Auto expiry check, temp cleanup

## Environment Variables

Required:
- `TELEGRAM_BOT_TOKEN`: Bot token from @BotFather
- `API_ID`: Telegram API ID from my.telegram.org
- `API_HASH`: Telegram API Hash from my.telegram.org
- `OWNER_ID`: Owner's Telegram user ID

Optional:
- `ENCRYPTION_KEY`: Key for AES-256 encryption

## Tech Stack
- Python 3.11+
- Pyrogram v2 (async Telegram MTProto)
- SQLite + aiosqlite (local database)
- cryptography (AES-256-GCM encryption)
- openpyxl (Excel processing)
- vobject (VCF processing)

## Running the Bot

```bash
python bot.py
```

## Recent Changes
- Initial Pyrogram v2 implementation
- SQLite database integration
- All 14 file processing features implemented
- Session management system
- Background tasks for auto cleanup

## User Preferences
- All interactions via keyboard buttons
- Markdown formatting for messages
- Auto-cleanup temporary files
- Session tracking for multi-step processes

## Credits
Created by: @KIFZLDEV
