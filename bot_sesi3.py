import os
import re
import time
import requests

# ==========================================
# KONFIGURASI UTAMA BOT ZUAN STORE
# ==========================================
TOKEN = os.getenv("BOT_TOKEN", "ISI_TOKEN_BOT_ANDA_DI_SINI")
ADMIN_ID = 8493708698
QRIS_FILE = "qris.jpg"

BASE_URL = f"https://telegram.org{TOKEN}"

user_sessions = {}

VPS_PAKET = {
    "1": {
        "nama": "VPS 1GB",
        "cpu": "1 vCPU",
        "ram": "1GB DDR4",
        "storage": "20GB NVMeGen4",
        "harga": "Rp 30.000",
    },
    "2": {
        "nama": "VPS 2GB",
        "cpu": "1 vCPU",
        "ram": "2GB DDR4",
        "storage": "30GB NVMeGen4",
        "harga": "Rp 40.000",
    },
    "3": {
        "nama": "VPS 4GB",
        "cpu": "2 vCPU",
        "ram": "4GB DDR4",
        "storage": "60GB NVMeGen4",
        "harga": "Rp 75.000",
    },
    "4": {
        "nama": "VPS 8GB",
        "cpu": "4 vCPU",
        "ram": "8GB DDR4",
        "storage": "100GB NVMeGen4",
        "harga": "Rp 130.000",
    },
    "5": {
        "nama": "VPS 12GB",
        "cpu": "6 vCPU",
        "ram": "12GB DDR4",
        "storage": "160GB NVMeGen4",
        "harga": "Rp 195.000",
    },
    "6": {
        "nama": "VPS 16GB",
        "cpu": "8 vCPU",
        "ram": "16GB DDR4",
        "storage": "200GB NVMeGen4",
        "harga": "Rp 275.000",
    },
}

VPS_LOKASI = {
    "1": "INDONESIA (140 ms)",
    "2": "JERMAN (114 ms)",
    "3": "SINGAPURA (30 ms)",
}

PANEL_PAKET = {
    "1gb": {
        "nama": "PANEL 1GB",
        "spec": "1GB RAM | 35% CPU | 1GB Disk",
        "durasi": {
            "1": {"hari": "1 Hari", "harga": "Rp 1.000"},
            "2": {"hari": "3 Hari", "harga": "Rp 2.000"},
            "3": {"hari": "5 Hari", "harga": "Rp 3.000"},
            "4": {"hari": "7 Hari", "harga": "Rp 4.000"},
            "5": {"hari": "14 Hari", "harga": "Rp 6.000"},
            "6": {"hari": "30 Hari", "harga": "Rp 10.000"},
        },
    },
    "2gb": {
        "nama": "PANEL 2GB",
        "spec": "2GB RAM | 65% CPU | 2GB Disk",
        "durasi": {
            "1": {"hari": "1 Hari", "harga": "Rp 2.000"},
            "2": {"hari": "3 Hari", "harga": "Rp 3.500"},
            "3": {"hari": "5 Hari", "harga": "Rp 5.000"},
            "4": {"hari": "7 Hari", "harga": "Rp 7.000"},
            "5": {"hari": "14 Hari", "harga": "Rp 10.000"},
            "6": {"hari": "30 Hari", "harga": "Rp 15.000"},
        },
    },
    "4gb": {
        "nama": "PANEL 4GB",
        "spec": "4GB RAM | 100% CPU | 4GB Disk",
        "durasi": {
            "1": {"hari": "1 Hari", "harga": "Rp 3.000"},
            "2": {"hari": "3 Hari", "harga": "Rp 5.000"},
            "3": {"hari": "5 Hari", "harga": "Rp 7.000"},
            "4": {"hari": "7 Hari", "harga": "Rp 10.000"},
            "5": {"hari": "14 Hari", "harga": "Rp 15.000"},
            "6": {"hari": "30 Hari", "harga": "Rp 25.000"},
        },
    },
    "unli": {
        "nama": "PANEL UNLIMITED",
        "spec": "UNLI RAM | UNLI CPU | UNLI Disk",
        "durasi": {
            "1": {"hari": "1 Hari", "harga": "Rp 4.000"},
            "2": {"hari": "3 Hari", "harga": "Rp 6.000"},
            "3": {"hari": "5 Hari", "harga": "Rp 9.000"},
            "4": {"hari": "7 Hari", "harga": "Rp 12.000"},
            "5": {"hari": "14 Hari", "harga": "Rp 18.000"},
            "6": {"hari": "30 Hari", "harga": "Rp 30.000"},
        },
    },
}

WELCOME_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
    ㅤㅤㅤㅤ⚡ 「 𝐙𝐔𝐀𝐍 𝐒𝐓𝐎𝐑𝐄 」 ⚡
  ㅤㅤㅤㅤ𝐂𝐄𝐏𝐀𝐓. 𝐒𝐓𝐀𝐁𝐈𝐋. 𝐓𝐀𝐍𝐏𝐀 𝐑𝐈𝐁𝐄𝐓.
ㅤㅤㅤ✦ ━━━━━━━━━━━━━━━━━━ ✦

ㅤㅤㅤㅤㅤㅤ ㅤ𝐖𝐄𝐋𝐂𝐎𝐌𝐄 𝐓𝐎
 ㅤㅤㅤㅤㅤ✦「 𝐙𝐔𝐀𝐍 𝐒𝐓𝐎𝐑𝐄 」✦ 

ㅤㅤㅤㅤㅤ「 𝚃𝚎𝚛𝚒𝚖𝚊 𝚔𝚊𝚜𝚒𝚑 𝚋𝚊𝚗𝚢𝚊𝚔 」 
│𝚞𝚍𝚊𝚑 𝚖𝚊𝚖𝚙𝚒𝚛 𝚍𝚊𝚗 𝚙𝚎𝚛𝚌𝚊𝚢𝚊 𝚜𝚊𝚖𝚊 𝚔𝚊𝚖𝚒  
│𝙳𝚒 𝚜𝚒𝚗𝚒 𝚔𝚊𝚔𝚊𝚔 𝚗𝚐𝚐𝚊𝚔 𝚌𝚞𝚖𝚊 𝚋𝚎𝚕𝚒 𝚙𝚛𝚘𝚍𝚞𝚔, 
│𝚝𝚊𝚙𝚒 𝚔𝚊𝚔𝚊𝚔 𝚓𝚞𝚐𝚊 𝚍𝚊𝚙𝚎𝚝  ㅤ
│𝙺𝙴𝙽𝚈𝙰𝙼𝙰𝙽𝙰𝙽 𝚍𝚊𝚗 𝙺𝙴𝙰𝙼𝙰𝙽𝙰𝙽.

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦
ㅤㅤㅤ𝐊𝐄𝐔𝐍𝐆𝐆𝐔𝐋𝐀𝐍 𝐁𝐄𝐋𝐈 𝐃𝐈 𝐊𝐀𝐌𝐈

1.ㅤㅤㅤㅤㅤ⚡ 𝐒𝐏𝐄𝐄𝐃 𝐍𝐆𝐄𝐁𝐔𝐓
ꜱᴇʀᴠᴇʀ ᴋᴀᴍɪ ᴍᴇᴍᴀᴋᴀɪ ɴᴠᴍᴇ ɢᴇɴ4 + 1ɢʙᴘꜱ.
ᴅɪᴊᴀᴍɪɴ ɴɢᴇʙᴜᴛ, ᴀɴᴛɪ ʟᴇᴍᴏᴛ, 
ᴀɴᴛɪ ɴɢᴇʟᴀɢ ʙᴜᴀᴛ ʙᴏᴛ, ᴡᴇʙ, ᴀᴛᴀᴜ ɢᴀᴍᴇ

2.ㅤㅤ🛡️ 𝐀𝐍𝐓𝐈 𝐃𝐎𝐖𝐍 - 𝐔𝐏𝐓𝐈𝐌𝐄 𝟗𝟗.𝟗%
ꜱᴇʀᴠᴇʀ ᴋᴀᴍɪ ᴅɪᴘᴀɴᴛᴀᴜ 24 ᴊᴀᴍ ɴᴏɴꜱᴛᴏᴘ.
ᴋᴀᴋᴀᴋ ʙɪꜱᴀ ᴛɪᴅᴜʀ ᴛᴇɴᴀɴɢ, 
ꜱᴇʀᴠᴇʀ ᴛᴇᴛᴀᴘ ᴊᴀʟᴀɴ ꜱᴛᴀʙɪʟ.

3.ㅤㅤㅤㅤㅤ🕹️ 𝐅𝐔𝐋𝐋 𝐊𝐎𝐍𝐓𝐑𝐎𝐋
ᴋᴀᴋᴀᴋ ʙᴇʙᴀꜱ ɪɴꜱᴛᴀʟʟ ᴀᴘᴀ ᴀᴊᴀ, 
ʙᴇʙᴀꜱ ᴀᴛᴜʀ ꜱᴇꜱᴜᴋᴀ ʜᴀᴛɪ.
ɪɴɪ ꜱᴇʀᴠᴇʀ ᴀɴᴅᴀ ʏᴀɴɢ ᴘᴜɴʏᴀ ᴋᴇɴᴅᴀʟɪ ᴘᴇɴᴜʜ.

4.ㅤ👨‍💼 𝐀𝐃𝐌𝐈𝐍 𝐅𝐀𝐒𝐓 𝐑𝐄𝐒𝐏𝐎𝐍 𝟐𝟒 𝐉𝐀𝐌
ɴɢɢᴀᴋ ᴀᴅᴀ ᴄᴇʀɪᴛᴀ ᴋᴀᴋᴀᴋ ᴅɪᴛɪᴅᴜʀɪɴ ᴀᴅᴍɪɴ.
ᴄʜᴀᴛ ᴅɪʙᴀʟᴀꜱ 1-5 ᴍᴇɴɪᴛ, 
ᴅɪʙᴀɴᴛᴜ ꜱᴀᴍᴘᴀɪ ʙᴇʀᴇꜱ.

5.ㅤㅤㅤㅤ💎 𝐅𝐔𝐋𝐋 𝐆𝐀𝐑𝐀𝐍𝐒𝐈
ᴋᴀʟᴀᴜ ꜱᴇʀᴠᴇʀ ᴅᴏᴡɴ ᴛᴀɴᴘᴀ ꜱᴇʙᴀʙ, ᴋᴀᴍɪ ɢᴀɴᴛɪ!
ᴋᴀᴋᴀᴋ ɴɢɢᴀᴋ ᴀᴋᴀɴ ʀᴜɢɪ ꜱᴇᴘᴇꜱᴇʀᴘᴜɴ.

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

ㅤㅤㅤㅤ🔥 𝙿𝚁𝙾𝙼𝙾 𝙷𝙰𝚁𝙸 𝙸𝙽𝙸 🔥
ㅤㅤ𝙱𝚎𝚕𝚒 𝚅𝙿𝚂 𝟸 𝙶𝙱 𝚔𝚎 𝚊𝚝𝚊𝚜 :
➤ㅤ𝙶𝚁𝙰𝚃𝙸𝚂 𝚂𝚎𝚝𝚞𝚙 𝚅𝙿𝚂 𝚜𝚊𝚖𝚙𝚎 𝚂𝚎𝚕𝚎𝚜𝚊𝚒!
➤ㅤ𝙶𝚁𝙰𝚃𝙸𝚂 𝙿𝚊𝚗𝚎𝚕 𝙿𝚝𝚎𝚛𝚘𝚍𝚊𝚌𝚝𝚢𝚕!

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

| Mau order yang mana nih ?
| Langsung klik aja di bawah, 
| jangan sampe kehabisan slotnya

ㅤㅤ「ㅤ𝐒𝐚𝐥𝐚𝐦 𝐬𝐮𝐤𝐬𝐞𝐬 𝐝𝐚𝐫𝐢 𝐙𝐔𝐀𝐍 𝐒𝐓𝐎𝐑𝐄ㅤ」

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

ㅤㅤㅤㅤ✨ 𝐆𝐀𝐒 𝐎𝐑𝐃𝐄𝐑 𝐒𝐄𝐊𝐀𝐑𝐀𝐍𝐆 ✨"""

VPS_LIST_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤㅤ⚡ 𝐙𝐔𝐀𝐍 𝐒𝐓𝐎𝐑𝐄 - 𝐕𝐏𝐒 𝐌𝐔𝐑𝐀𝐇 ⚡
  ㅤㅤ  𝙽𝚅𝙼𝚎 𝙶𝚎𝚗𝟺 | 𝙺𝚅𝙼 | 𝙵𝚞𝚕𝚕 𝚁𝚘𝚘𝚝
  ㅤㅤ  𝙰𝚔𝚝𝚒𝚏 𝟷-𝟸 𝙼𝚎𝚗𝚒𝚝. 𝚃𝚊𝚗𝚙𝚊 𝚁𝚒𝚋𝚎𝚝.
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  ┌─► 1 - VPS 1GB -> Rp 30.000/Bln
  │     ├─► CPU     -> 1 vCPU
  │     ├─► RAM     -> 1GB DDR4
  │     └─► STORAGE -> 20GB NVMeGen4
  │
  ├─► 2 - VPS 2GB -> Rp 40.000/Bln
  │     ├─► CPU     -> 1 vCPU
  │     ├─► RAM     -> 2GB DDR4
  │     └─► STORAGE -> 30GB NVMeGen4
  │
  ├─► 3 - VPS 4GB -> Rp 75.000/Bln
  │     ├─► CPU     -> 2 vCPU
  │     ├─► RAM     -> 4GB DDR4
  │     └─► STORAGE -> 60GB NVMeGen4
  │
  ├─► 4 - VPS 8GB -> Rp 130.000/Bln
  │     ├─► CPU     -> 4 vCPU
  │     ├─► RAM     -> 8GB DDR4
  │     └─► STORAGE -> 100GB NVMeGen4
  │
  ├─► 5 - VPS 12GB -> Rp 195.000/Bln
  │     ├─► CPU     -> 6 vCPU
  │     ├─► RAM     -> 12GB DDR4
  │     └─► STORAGE -> 160GB NVMeGen4
  │
  └─► 6 - VPS 16GB -> Rp 275.000/Bln
        ├─► CPU     -> 8 vCPU
        ├─► RAM     -> 16GB DDR4
        └─► STORAGE -> 200GB NVMeGen4
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦  

🚨 𝐍𝐎𝐓𝐄 : 𝙷𝚊𝚛𝚐𝚊 𝚈𝚊𝚗𝚐 𝚂𝚞𝚍𝚊𝚑 𝚃𝚎𝚛𝚝𝚎𝚛𝚊 
𝚍𝚒𝚊𝚝𝚊𝚜 𝙸𝚝𝚞 𝚂𝚞𝚍𝚊𝚑 𝚃𝚎𝚛𝚖𝚊𝚜𝚞𝚔 1 𝙰𝚔𝚞𝚗 𝚅𝙿𝚂 
𝙿𝚛𝚒𝚋𝚊𝚍𝚒, 𝙱𝚞𝚔𝚊𝚗 𝚂𝚎𝚛𝚟𝚎𝚛 𝚅𝙿𝚂 𝚂𝚊𝚓𝚊 
𝙷𝚊𝚛𝚊𝚙 𝙳𝚒𝚋𝚊𝚌𝚊 𝚃𝚎𝚛𝚕𝚎𝚋𝚒𝚑 𝙳𝚊𝚑𝚞𝚕𝚞 
𝚂𝚎𝚋𝚎𝚕𝚞𝚖 𝙼𝚎𝚖𝚋𝚎𝚕𝚒

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦
ㅤㅤㅤㅤ𝐊𝐥𝐢𝐤 𝐩𝐚𝐤𝐞𝐭 𝐧𝐲𝐚 𝐝𝐢 𝐛𝐚𝐰𝐚𝐡 👇"""

LOKASI_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤㅤㅤㅤㅤ🌍 𝐋𝐎𝐊𝐀𝐒𝐈 𝐒𝐄𝐑𝐕𝐄𝐑 🌍
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

      📍 Lokasi ngaruh ke PING !
         Makin deket, makin ngebut!

  ╭─► [1] 𝐈𝐍𝐃𝐎𝐍𝐄𝐒𝐈𝐀  — 140 ms
  │     ├─➤ REKOMENDASI | Paling Stabil
  │     ╰─➤ Cocok Buat Bot / Web
  │
  ├─► [2] 𝐉𝐄𝐑𝐌𝐀𝐍    — 114 ms
  │     ├─➤ REKOMENDASI | Paling Enak
  │     ╰─➤ PING SEDANG, Buat Game / Bot
  │
  ╰─► [3] 𝐒𝐈𝐍𝐆𝐀𝐏𝐔𝐑𝐀 — 30 ms
        ├─➤ STABIL | Buat Asia
        ╰─➤ Alternatif Paling Aman

ㅤㅤㅤㅤㅤKlik lokasi nya 👇"""

OS_TEXT = """✦ ━━━━━━━━━━━━━━━━ ✦
  ㅤㅤㅤ🖥️ 𝐒𝐈𝐒𝐓𝐄𝐌 𝐎𝐏𝐄𝐑𝐀𝐒𝐈 🖥️
✦━━━━━━━━━━━━━━━━━━━━━━━━━✦

  ▸ 𝐔𝐁𝐔𝐍𝐓𝐔
    Paling mudah. Cocok buat pemula.

  ▸ 𝐃𝐄𝐁𝐈𝐀𝐍
    Paling stabil. Favorit pro.

  ▸ 𝐀𝐋𝐌𝐀𝐋𝐈𝐍𝐔𝐗
    Rasa enterprise. Tetap ringan.

  ▸ 𝐑𝐎𝐂𝐊𝐘𝐋𝐈𝐍𝐔𝐗
    Kuat dan bisa diandalkan.

ㅤㅤㅤㅤㅤKlik OS nya di bawah 👇"""

PANEL_LIST_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤ🔥 𝐙𝐔𝐀𝐍 𝐒𝐓𝐎𝐑𝐄 - 𝐏𝐀𝐍𝐄𝐋 𝐏𝐓𝐄𝐑𝐎 🔥
  ㅤㅤ  𝙰𝚗𝚝𝚒 𝙳𝙳𝚘𝚂 | 𝙽𝚅𝙼𝚎 𝙶𝚎𝚗𝟺 | 𝟸𝟺 𝙹𝚊𝚖
  ㅤㅤ  𝚂𝚞𝚙𝚙𝚘𝚛𝚝 𝙱𝚘𝚝 𝚆𝙰, 𝚃𝚎𝚕𝚎 & 𝚂𝚌𝚛𝚒𝚙𝚝
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  ┌─► 📦 𝐏𝐀𝐍𝐄𝐋 𝟏𝐆𝐁
  │     ├─► 1 Hari  -> Rp 1.000
  │     ├─► 3 Hari  -> Rp 2.000
  │     ├─► 5 Hari  -> Rp 3.000
  │     ├─► 7 Hari  -> Rp 4.000
  │     ├─► 14 Hari -> Rp 6.000
  │     └─► 30 Hari -> Rp 10.000
  │
  ├─► 📦 𝐏𝐀𝐍𝐄𝐋 𝟐𝐆𝐁
  │     ├─► 1 Hari  -> Rp 2.000
  │     ├─► 3 Hari  -> Rp 3.500
  │     ├─► 5 Hari  -> Rp 5.000
  │     ├─► 7 Hari  -> Rp 7.000
  │     ├─► 14 Hari -> Rp 10.000
  │     └─► 30 Hari -> Rp 15.000
  │
  ├─► 📦 𝐏𝐀𝐍𝐄𝐋 𝟒𝐆𝐁
  │     ├─► 1 Hari  -> Rp 3.000
  │     ├─► 3 Hari  -> Rp 5.000
  │     ├─► 5 Hari  -> Rp 7.000
  │     ├─► 7 Hari  -> Rp 10.000
  │     ├─► 14 Hari -> Rp 15.000
  │     └─► 30 Hari -> Rp 25.000
  │
  └─► 👑 𝐏𝐀𝐍𝐄𝐋 𝐔𝐍𝐋𝐈𝐌𝐈𝐓𝐄𝐃
        ├─► 1 Hari  -> Rp 4.000
        ├─► 3 Hari  -> Rp 6.000
        ├─► 5 Hari  -> Rp 9.000
        ├─► 7 Hari  -> Rp 12.000
        ├─► 14 Hari -> Rp 18.000
        └─► 30 Hari -> Rp 30.000

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦
ㅤㅤㅤ𝐏𝐢𝐥𝐢𝐡 𝐤𝐚𝐩𝐚𝐬𝐢𝐭𝐚𝐬 𝐏𝐚𝐧𝐞𝐥 𝐝𝐢 𝐛𝐚𝐰𝐚𝐡 👇"""

USERNAME_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤㅤㅤ👤 𝐀𝐓𝐔𝐑 𝐔𝐒𝐄𝐑𝐍𝐀𝐌𝐄 𝐊𝐀𝐌𝐔 👤
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  Ketik username yang kamu mau.
  Contoh : zuanstore

  ⚠️ Syarat Username :
    - Huruf kecil semua (a-z)
    - Tidak boleh ada spasi
    - Tidak boleh simbol aneh

  Ketik dan kirim langsung di chat 👇"""

QRIS_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤㅤㅤ📲 𝐏𝐄𝐌𝐁𝐀𝐘𝐀𝐑𝐀𝐍 𝐕𝐈𝐀 𝐐𝐑𝐈𝐒 📲
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  Silakan scan QR di atas menggunakan
  aplikasi E-Wallet atau Mobile Banking
  (DANA / OVO / GoPay / ShopeePay / BCA / dll).

  ⚠️ PENTING :
    - Transfer sesuai nominal TOTAL tagihan
    - Setelah transfer, WAJIB kirim foto
    bukti transfer langsung ke chat ini!

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦"""

VALID_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ㅤㅤ✅ 𝐏𝐄𝐌𝐁𝐀𝐘𝐀𝐑𝐀𝐍 𝐁𝐄𝐑𝐇𝐀𝐒𝐈𝐋 ✅
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  Terima kasih kak! Pembayaran kamu sudah kami terima dan diverifikasi.

  ⏳ Akun / Server kamu sedang diproses oleh Admin ZUAN STORE (estimasi 1-5 menit). Mohon ditunggu sebentar ya kak! 🙏

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦"""

TOLAK_TEXT = """✦ ━━━━━━━━━━━━━━━━━━━ ✦
  ❌ 𝐌𝐎𝐇𝐎𝐍 𝐌𝐀𝐀𝐅 𝐘𝐀 𝐊𝐀𝐊 ❌
✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦

  Bukti pembayaran yang kamu kirim belum valid / dana belum masuk.

  Silakan cek kembali mutasi transaksi kamu dan kirim ulang bukti transfer yang benar, atau hubungi Admin.

✦━━━━━━━━━━━━━━━━━━━━━━━━━━✦"""

# ==========================================
# FUNGSI HELPER API TELEGRAM
# ==========================================
def send_msg(chat_id, text, keyboard=None):
    payload = {"chat_id": chat_id, "text": text}
    if keyboard:
        payload["reply_markup"] = {"inline_keyboard": keyboard}
    requests.post(f"{BASE_URL}/sendMessage", json=payload)

def send_photo(chat_id, photo_path_or_id, caption, keyboard=None):
    if os.path.exists(photo_path_or_id):
        with open(photo_path_or_id, "rb") as f:
            data = {"chat_id": str(chat_id), "caption": caption}
            if keyboard:
                data["reply_markup"] = json.dumps({"inline_keyboard": keyboard})
            requests.post(f"{BASE_URL}/sendPhoto", data=data, files={"photo": f}, timeout=30)
    else:
        payload = {"chat_id": chat_id, "photo": photo_path_or_id, "caption": caption}
        if keyboard:
            payload["reply_markup"] = {"inline_keyboard": keyboard}
        requests.post(f"{BASE_URL}/sendPhoto", json=payload, timeout=20)

def kirim_welcome(chat_id):
    user_sessions[chat_id] = {}
    kb = [
        [{"text": "ORDER VPS", "callback_data": "menu_vps", "style": "primary"}],
        [{"text": "ORDER PANEL", "callback_data": "menu_panel", "style": "danger"}],
    ]
    send_msg(chat_id, WELCOME_TEXT, kb)

def kirim_invoice_payment(chat_id, sesi):
    if sesi["jenis"] == "VPS":
        detail = f"▸ Produk : {sesi['paket_nama']}\n▸ CPU : {sesi['cpu']}\n▸ RAM : {sesi['ram']}\n▸ Storage : {sesi['storage']}\n▸ Lokasi : {sesi['lokasi']}\n▸ OS : {sesi['os']}\n▸ Username : {sesi['username']}\n▸ Durasi : 30 Hari (1 Bulan)\n▸ Total : {sesi['harga']}"
    else:
        detail = f"▸ Produk : {sesi['paket_nama']}\n▸ Durasi : {sesi['durasi']}\n▸ Username : {sesi['username']}\n▸ Total : {sesi['harga']}"
    teks_lock = f"""✦━━━━━━━━━━━━━━━━━━✦
  🔒 ORDER BERHASIL DILOCK 🔒
✦━━━━━━━━━━━━━━━━━━✦
📋 RINCIAN PESANAN :
{detail}
✦━━━━━━━━━━━━━━━━━━✦
💳 METODE PEMBAYARAN :
🏦 SEABANK : 901234567890 (A/N ZUAN STORE)
📱 GOPAY : 081234567890 (A/N ZUAN STORE)
⚠️ DANA : Sedang Gangguan (Gunakan QRIS)
Atau klik tombol QRIS di bawah untuk scan otomatis dari semua E-Wallet/Bank 👇"""
    kb = [
        [{"text": "BAYAR VIA QRIS", "callback_data": "pay_qris", "style": "primary"}],
        [{"text": "BATALKAN ORDER", "callback_data": "batal_order", "style": "danger"}],
    ]
    sesi["step"] = "menunggu_bukti"
    send_msg(chat_id, teks_lock, kb)

# ==========================================
# LOGIKA UTAMA BOT
# ==========================================
def jalankan_bot():
    offset = 0
    print("Bot ZUAN STORE berhasil dijalankan!")
    while True:
        try:
            res = requests.get(f"{BASE_URL}/getUpdates", params={"offset": offset, "timeout": 30}, timeout=35).json()
            for update in res.get("result", []):
                offset = update["update_id"] + 1

                if "message" in update:
                    msg = update["message"]
                    chat_id = msg["chat"]["id"]
                    user_info = msg.get("from", {})
                    nama_user = user_info.get("first_name", "Pelanggan")
                    username_tele = f"@{user_info['username']}" if user_info.get("username") else "Tidak ada username"

                    if msg.get("text") == "/start":
                        kirim_welcome(chat_id)
                        continue

                    sesi = user_sessions.get(chat_id, {})

                    if "text" in msg and sesi.get("step") == "input_username":
                        uname = msg["text"].strip()
                        if not re.match(r"^[a-z0-9]+$", uname):
                            send_msg(chat_id, "⚠️ Format username salah! Harap gunakan huruf kecil saja tanpa spasi/simbol (contoh: zuanstore). Silakan ketik ulang:")
                            continue
                        sesi["username"] = uname

                        if sesi["jenis"] == "VPS":
                            sesi["step"] = "konfirmasi_vps"
                            ringkasan = f"""✦━━━━━━━━━━━━━━━━━━✦
  📋 RINGKASAN ORDER KAMU 📋
✦━━━━━━━━━━━━━━━━━━✦
▸ Paket VPS : {sesi['paket_nama']}
▸ CPU : {sesi['cpu']}
▸ RAM : {sesi['ram']}
▸ Storage : {sesi['storage']}
▸ Lokasi Server : {sesi['lokasi']}
▸ Sistem Operasi : {sesi['os']}
▸ Durasi : 30 Hari (1 Bulan)
▸ Username : {sesi['username']}
▸ Total Harga : {sesi['harga']}
✦━━━━━━━━━━━━━━━━━━✦
Apakah data pesanan sudah sesuai?"""
                            kb = [
                                [{"text": "✅ YA LANJUT", "callback_data": "vps_ya_lanjut", "style": "success"}],
                                [{"text": "❌ BATAL", "callback_data": "batal_order", "style": "danger"}],
                            ]
                            send_msg(chat_id, ringkasan, kb)
                        elif sesi["jenis"] == "PANEL":
                            sesi["step"] = "konfirmasi_panel"
                            ringkasan = f"""✦━━━━━━━━━━━━━━━━━━✦
  📋 RINGKASAN ORDER KAMU 📋
✦━━━━━━━━━━━━━━━━━━✦
▸ Paket Panel : {sesi['paket_nama']}
▸ Masa Aktif : {sesi['durasi']}
▸ Username : {sesi['username']}
▸ Total Harga : {sesi['harga']}
✦━━━━━━━━━━━━━━━━━━✦
Apakah data pesanan sudah sesuai?"""
                            kb = [
                                [{"text": "✅ LANJUT", "callback_data": "panel_lanjut_bayar", "style": "success"}],
                                [{"text": "❌ BATAL", "callback_data": "batal_order", "style": "danger"}],
                            ]
                            send_msg(chat_id, ringkasan, kb)
                        continue

                    if "photo" in msg and sesi.get("step") == "menunggu_bukti":
                        file_id = msg["photo"][-1]["file_id"]
                        send_msg(chat_id, "⌛ Bukti pembayaran diterima! Sedang diteruskan ke Admin ZUAN STORE untuk pengecekan...")
                        if sesi["jenis"] == "VPS":
                            info_order = f"Produk: {sesi['paket_nama']} ({sesi['lokasi']} | {sesi['os']})\nUsername: {sesi['username']}\nTotal: {sesi['harga']}"
                        else:
                            info_order = f"Produk: {sesi['paket_nama']} ({sesi['durasi']})\nUsername: {sesi['username']}\nTotal: {sesi['harga']}"
                        caption_admin = f"🔔 ORDERAN BARU MASUK! 🔔\n👤 Pelanggan: {nama_user} ({username_tele})\n🆔 ID User: {chat_id}\n\n📦 Detail Order:\n{info_order}"
                        kb_admin = [[{"text": "✅ VALID", "callback_data": f"admin_valid_{chat_id}", "style": "success"}, {"text": "❌ TOLAK", "callback_data": f"admin_tolak_{chat_id}", "style": "danger"}]]
                        send_photo(ADMIN_ID, file_id, caption_admin, kb_admin)
                        continue

                elif "callback_query" in update:
                    cb = update["callback_query"]
                    chat_id = cb["message"]["chat"]["id"]
                    msg_id = cb["message"]["message_id"]
                    data = cb["data"]
                    requests.post(f"{BASE_URL}/answerCallbackQuery", json={"callback_query_id": cb["id"]}, timeout=10)

                    if data == "batal_order":
                        kirim_welcome(chat_id)
                    elif data == "menu_vps":
                        user_sessions[chat_id] = {"jenis": "VPS"}
                        kb = [
                            [{"text": "1", "callback_data": "vps_pkg_1", "style": "primary"}, {"text": "4", "callback_data": "vps_pkg_4", "style": "primary"}],
                            [{"text": "2", "callback_data": "vps_pkg_2", "style": "primary"}, {"text": "5", "callback_data": "vps_pkg_5", "style": "primary"}],
                            [{"text": "3", "callback_data": "vps_pkg_3", "style": "primary"}, {"text": "6", "callback_data": "vps_pkg_6", "style": "success"}],
                            [{"text": "⬅️ KEMBALI", "callback_data": "batal_order", "style": "danger"}],
                        ]
                        send_msg(chat_id, VPS_LIST_TEXT, kb)
                    elif data.startswith("vps_pkg_"):
                        paket_id = data.replace("vps_pkg_", "")
                        p = VPS_PAKET[paket_id]
                        s = user_sessions.get(chat_id, {"jenis": "VPS"})
                        s.update({"paket_nama": p["nama"], "cpu": p["cpu"], "ram": p["ram"], "storage": p["storage"], "harga": p["harga"]})
                        user_sessions[chat_id] = s
                        kb = [
                            [{"text": "1 - INDONESIA", "callback_data": "vps_loc_1", "style": "danger"}, {"text": "2 - JERMAN", "callback_data": "vps_loc_2", "style": "warning"}],
                            [{"text": "3 - SINGAPURA", "callback_data": "vps_loc_3", "style": "success"}],
                            [{"text": "❌ BATAL", "callback_data": "batal_order", "style": "danger"}],
                        ]
                        send_msg(chat_id, LOKASI_TEXT, kb)
                    elif data.startswith("vps_loc_"):
                        lok_id = data.replace("vps_loc_", "")
                        user_sessions[chat_id]["lokasi"] = VPS_LOKASI[lok_id]
                        kb = [
                            [{"text": "UBUNTU", "callback_data": "vps_os_UBUNTU", "style": "primary"}, {"text": "DEBIAN", "callback_data": "vps_os_DEBIAN", "style": "success"}],
                            [{"text": "ALMALINUX", "callback_data": "vps_os_ALMALINUX", "style": "warning"}, {"text": "ROCKYLINUX", "callback_data": "vps_os_ROCKYLINUX", "style": "danger"}],
                            [{"text": "❌ BATAL", "callback_data": "batal_order", "style": "danger"}],
                        ]
                        send_msg(chat_id, OS_TEXT, kb)
                    elif data.startswith("vps_os_"):
                        os_pilihan = data.replace("vps_os_", "")
                        user_sessions[chat_id]["os"] = os_pilihan
                        user_sessions[chat_id]["step"] = "input_username"
                        send_msg(chat_id, USERNAME_TEXT)
                    elif data == "vps_ya_lanjut":
                        user_sessions[chat_id]["step"] = "input_username"
                        send_msg(chat_id, USERNAME_TEXT)
                    elif data == "menu_panel":
                        user_sessions[chat_id] = {"jenis": "PANEL"}
                        kb = [
                            [{"text": "📦 PANEL 1GB", "callback_data": "pnl_cap_1gb", "style": "primary"}, {"text": "📦 PANEL 2GB", "callback_data": "pnl_cap_2gb", "style": "primary"}],
                            [{"text": "📦 PANEL 4GB", "callback_data": "pnl_cap_4gb", "style": "primary"}, {"text": "👑 PANEL UNLI", "callback_data": "pnl_cap_unli", "style": "success"}],
                            [{"text": "⬅️ KEMBALI", "callback_data": "batal_order", "style": "danger"}],
                        ]
                        send_msg(chat_id, PANEL_LIST_TEXT, kb)
                    elif data.startswith("pnl_cap_"):
                        cap = data.replace("pnl_cap_", "")
                        user_sessions[chat_id]["cap_key"] = cap
                        user_sessions[chat_id]["paket_nama"] = PANEL_PAKET[cap]["nama"]
                        durasi_info = PANEL_PAKET[cap]["durasi"]
                        teks_durasi = f"""✦━━━━━━━━━━━━━━━━━━✦
  🔥 {PANEL_PAKET[cap]['nama']} - PILIH DURASI 🔥
✦━━━━━━━━━━━━━━━━━━✦
  ▸ Spec : {PANEL_PAKET[cap]['spec']}
  ▸ [1] 1 Hari  -> {durasi_info['1']['harga']}
  ▸ [2] 3 Hari  -> {durasi_info['2']['harga']}
  ▸ [3] 5 Hari  -> {durasi_info['3']['harga']}
  ▸ [4] 7 Hari  -> {durasi_info['4']['harga']}
  ▸ [5] 14 Hari -> {durasi_info['5']['harga']}
  ▸ [6] 30 Hari -> {durasi_info['6']['harga']}

  Klik durasi di bawah 👇"""
                        kb = [
                            [{"text": "1 Hari (Rp 1.000)", "callback_data": "pnl_dur_1", "style": "danger"}, {"text": "7 Hari (Rp 4.000)", "callback_data": "pnl_dur_4", "style": "danger"}],
                            [{"text": "3 Hari (Rp 2.000)", "callback_data": "pnl_dur_2", "style": "warning"}, {"text": "14 Hari (Rp 6.000)", "callback_data": "pnl_dur_5", "style": "warning"}],
                            [{"text": "5 Hari (Rp 3.000)", "callback_data": "pnl_dur_3", "style": "success"}, {"text": "30 Hari (Rp 10.000)", "callback_data": "pnl_dur_6", "style": "success"}],
                            [{"text": "❌ BATAL", "callback_data": "batal_order", "style": "danger"}],
                        ]
                        send_msg(chat_id, teks_durasi, kb)
                    elif data.startswith("pnl_dur_"):
                        dur_key = data.replace("pnl_dur_", "")
                        sesi = user_sessions[chat_id]
                        cap = sesi["cap_key"]
                        dur_info = PANEL_PAKET[cap]["durasi"][dur_key]
                        sesi["durasi"] = dur_info["hari"]
                        sesi["harga"] = dur_info["harga"]
                        sesi["step"] = "input_username"
                        send_msg(chat_id, USERNAME_TEXT)
                    elif data == "panel_lanjut_bayar":
                        kirim_invoice_payment(chat_id, user_sessions[chat_id])
                    elif data == "pay_qris":
                        if os.path.exists(QRIS_FILE):
                            send_photo(chat_id, QRIS_FILE, QRIS_TEXT, [[{"text": "⬅️ KEMBALI", "callback_data": "batal_order", "style": "danger"}]])
                        else:
                            send_msg(chat_id, QRIS_TEXT + "\n\n[QRIS belum dipasang di folder bot]")
                    elif data.startswith("admin_valid_") and chat_id == ADMIN_ID:
                        target_user = int(data.split("_")[-1])
                        send_msg(target_user, VALID_TEXT)
                        send_msg(ADMIN_ID, f"✅ Orderan user {target_user} berhasil di-ACC! Pesan konfirmasi telah dikirim ke pelanggan.")
                        user_sessions.pop(target_user, None)
                    elif data.startswith("admin_tolak_") and chat_id == ADMIN_ID:
                        target_user = int(data.split("_")[-1])
                        send_msg(target_user, TOLAK_TEXT)
                        send_msg(ADMIN_ID, f"❌ Orderan user {target_user} ditolak! Pelanggan diminta mengirim ulang bukti transfer.")
        except Exception as e:
            print("Loop Error:", e)
            time.sleep(3)

if __name__ == "__main__":
    jalankan_bot
