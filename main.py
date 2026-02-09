import time
import random
import os
from colorama import Fore, Style, init

# Initialize Colorama
init()

# --- COLOR CONSTANTS ---
COLOR_NORMAL = Fore.WHITE + Style.BRIGHT
COLOR_GLITCH = Fore.MAGENTA + Style.BRIGHT
COLOR_ERROR = Fore.RED + Style.BRIGHT
COLOR_SUCCESS = Fore.GREEN + Style.BRIGHT
COLOR_WARNING = Fore.YELLOW + Style.BRIGHT
COLOR_RESET = Style.RESET_ALL

# --- ASCII ART ---
GAME_TITLE_ASCII = r"""
 ______   _     _ _     _ _______ ______  _     _ _______ _______ _______ _______ 
| _____| | |   | | |   | |  _____|  ____| | |   | |  _____|__   __|  _____|  ____| 
| |      | |   | | |___| | |____ | |____  | |___| | |____    | |   | |____ | |____ 
| |      | |   | | _____ |  ____|  ____| | _____ |  ____|   | |   |  ____|  ____|
| |____  | |___| | |   | | |_____| |____  | |   | | |_____   | |   | |_____| |____ 
|______| |_______|_|   |_|_______|______| |_|   |_|_______|  |_|   |_______|______| 
                                                                                    
 """

# --- GAME STATE ---
game_state = {
    "player_name": "",
    "sanity": 100,
    "corruption": 0,
    "inventory": [],
    "elara_defeated": False,
    "has_source_code_fragment": False
}

MAX_SANITY = 100
SANITY_THRESHOLD = 30

# --- HELPER FUNCTIONS ---
def display_text(text, sanity_check=True, delay=0.03):
    """
    Menampilkan teks narasi. Jika sanity rendah, teks akan menjadi aneh.
    """
    if sanity_check and game_state["sanity"] < SANITY_THRESHOLD:
        typo_map = {
            'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5', 't': '7',
            'A': '4', 'E': '3', 'I': '1', 'O': '0', 'S': '5', 'T': '7'
        }
        glitched_text = "".join([typo_map.get(char, char) for char in text])
        colored_text = f"{COLOR_GLITCH}[⛔ G.L.I.T.C.H.E.D R.E.A.L.I.T.Y ⛔] {glitched_text}{COLOR_RESET}"
    else:
        colored_text = f"{COLOR_NORMAL}{text}{COLOR_RESET}"

    print("\n")
    for char in colored_text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print("\n")
    time.sleep(1) # Jeda setelah teks selesai muncul

def get_player_choice(options, sanity_check=True):
    """
    Mendapatkan pilihan pemain dari daftar opsi.
    Pemain bisa menekan '0' kapan saja untuk membuka menu sistem.
    """
    while True:
        print(f"{COLOR_WARNING}\n--- PERINTAH MASUKAN ---{COLOR_RESET}")
        print(f"{COLOR_SUCCESS}0. AKSES MENU SISTEM (Stats/Inventory/Exit) ⚙️{COLOR_RESET}")
        
        valid_options = []
        for i, option in enumerate(options):
            # Jika Sanity rendah, opsi pertama terganggu
            if sanity_check and game_state["sanity"] < SANITY_THRESHOLD and i == 0:
                print(f"{COLOR_GLITCH}{i + 1}. [DATA TERKORUPSI: OPSI TIDAK TERSEDIA]{COLOR_RESET}")
            else:
                print(f"{COLOR_NORMAL}{i + 1}. {option}{COLOR_RESET}")
                valid_options.append(str(i + 1))

        choice = input(f"{COLOR_SUCCESS}>>> Masukkan angka pilihan: {COLOR_RESET}").strip()
        
        if choice == "0":
            handle_menu_options()
            continue
            
        if choice in valid_options:
            return choice
        else:
            print(f"{COLOR_ERROR}Input tidak valid. Silahkan pilih angka yang tersedia.{COLOR_RESET}")

def add_item_to_inventory(item):
    """
    Menambahkan item ke inventory pemain.
    """
    game_state["inventory"].append(item)
    display_text(f"{COLOR_SUCCESS}✨ Kamu mendapatkan: {item}! ✨{COLOR_RESET}")

def check_item_in_inventory(item):
    """
    Memeriksa apakah pemain memiliki item tertentu.
    """
    return item in game_state["inventory"]

def decrease_sanity(amount):
    """
    Mengurangi kewarasan pemain.
    """
    game_state["sanity"] -= amount
    if game_state["sanity"] < 0:
        game_state["sanity"] = 0
    display_text(f"{COLOR_GLITCH}🧠 Kewarasanmu menurun {amount}%. Saat ini: {game_state['sanity']}%{COLOR_RESET}")
    if game_state["sanity"] < SANITY_THRESHOLD:
        display_text(f"{COLOR_GLITCH}Pikiranmu mulai terdistorsi. Realitas terasa goyah.{COLOR_RESET}", sanity_check=False)

def add_corruption(amount):
    """Menambah tingkat korupsi data."""
    game_state["corruption"] += amount
    display_text(f"{COLOR_GLITCH}⚠️ PERINGATAN SISTEM: Korupsi Data meningkat {amount}%!{COLOR_RESET}")
    if game_state["corruption"] >= 50:
        display_text(f"{COLOR_GLITCH}Realitas di sekitarmu mulai melambat. Suara-suara statis terdengar keras.{COLOR_RESET}")

def game_over(ending_text):
    """
    Mengakhiri game dengan pesan tertentu.
    """
    display_text(f"{COLOR_ERROR}--- 💀 GAME OVER 💀 ---\n{ending_text}{COLOR_RESET}", sanity_check=False)
    time.sleep(3)
    exit()

def get_username():
    """
    Mencoba mendapatkan nama user PC.
    """
    try:
        return os.getlogin()
    except OSError:
        return "Anonim"

def display_stats():
    print(f"{COLOR_WARNING}\n==============================")
    print("       STATISTIK PEMAIN       ")
    print("==============================" + f"{COLOR_RESET}")
    print(f"{COLOR_NORMAL}USER: {game_state['player_name']}")
    s_bar = "█" * (game_state['sanity'] // 10)
    print(f"SANITY : [{s_bar:<10}] {game_state['sanity']}%")
    c_bar = "█" * (game_state['corruption'] // 10)
    print(f"CORRUPT: [{c_bar:<10}] {game_state['corruption']}%")
    inv = ", ".join(game_state['inventory']) if game_state['inventory'] else "KOSONG"
    print(f"ITEMS  : {inv}")
    print(f"{COLOR_WARNING}=============================={COLOR_RESET}\n")

def handle_menu_options():
    while True:
        display_stats()
        print(f"{COLOR_WARNING}--- MENU SISTEM ---{COLOR_RESET}")
        print(f"1. Lanjutkan Permainan")
        print(f"2. Force Quit (Keluar)")
        choice = input(f"{COLOR_SUCCESS}>>> Pilihan: {COLOR_RESET}").strip()
        if choice == "1": break
        if choice == "2": game_over("User memilih untuk memutus koneksi.")
        else: print(f"{COLOR_ERROR}Command not recognized.{COLOR_RESET}")

def tampilkan_panduan():
    print(f"{COLOR_WARNING}==================================================")
    print("             MANUAL SISTEM & BRIEFING             ")
    print("==================================================" + f"{COLOR_RESET}")
    display_text("PREMISE:", sanity_check=False, delay=0.01)
    print("- Anda adalah seorang 'User' yang terjebak dalam file game tua yang korup.")
    print("- Dunia ini adalah 'Glitch Kingdom', tempat di mana sihir adalah kode dan monster adalah bug.")
    
    display_text("TUJUAN:", sanity_check=False, delay=0.01)
    print("- Bertahan hidup dan temukan jalan keluar ke dunia nyata.")
    print("- Kumpulkan 'Source Code Fragment' untuk melakukan Force Quit yang aman.")
    
    display_text("MUSUH UTAMA:", sanity_check=False, delay=0.01)
    print("- ELARA: Entitas Virus yang menyamar sebagai pemandu. Tujuannya adalah mengambil alih tubuh Anda.")
    
    display_text("MEKANIK:", sanity_check=False, delay=0.01)
    print("- SANITY   : Menjaga kewarasan. Jika < 30%, realitas akan hancur.")
    print("- CORRUPT  : Jangan biarkan data Anda terhapus oleh korupsi.")
    print("- MENU (0) : Akses statistik kapan saja.")
    print(f"{COLOR_WARNING}=================================================={COLOR_RESET}")
    input(f"\n{COLOR_SUCCESS}Tekan Enter untuk memulai sinkronisasi jiwa...{COLOR_RESET}")

def reset_game():
    global game_state
    game_state = {
        "player_name": "",
        "sanity": 100,
        "corruption": 0,
        "inventory": [],
        "elara_defeated": False,
        "has_source_code_fragment": False
    }

# --- GAME CHAPTERS ---
def prolog():
    print(f"{COLOR_GLITCH}{GAME_TITLE_ASCII}{COLOR_RESET}")
    display_text(f"{COLOR_WARNING}Selamat datang di The Glitch Kingdom: Arsip Terlarang! 👑💾{COLOR_RESET}", sanity_check=False)
    display_text("Sebuah game lama. Sebuah file yang seharusnya sudah lama terhapus... 💾")
    
    player_name_input = input(f"{COLOR_SUCCESS}>>> Siapa namamu, user? {COLOR_RESET}")
    game_state["player_name"] = player_name_input

    display_text("Layar berkedip. Kode-kode biner menari-nari di retinamu. 💻✨")
    time.sleep(2)
    display_text(f"Teks narasi muncul di konsol: 'Nama ini... {game_state['player_name']}... sudah lama terhapus. Mengapa kau kembali?' ❓")
    time.sleep(2)
    display_text("Kamu merasa ditarik, seolah-olah jiwamu melewati firewall digital. 🌐")
    display_text("Kesadaranmu kembali. Kamu terbangun di hutan. Pepohonan di sekelilingmu bukan dari kayu, melainkan kumpulan angka biner 0 dan 1 yang bercahaya hijau redup. 🌳🌲0️⃣1️⃣")
    display_text("Suara desiran angin seperti korupsi data yang berbisik. 🌬️👻")
    
    username = get_username()
    if username != "Anonim":
        display_text(f"{COLOR_GLITCH}Sebuah bisikan aneh terdengar di benakmu, seolah-olah dari luar dunia ini: 'Apakah itu kamu, {username}?' 😨{COLOR_RESET}", sanity_check=False)
        time.sleep(2)
    
    display_text("Di tanganmu, kamu menemukan sebuah 'Pedang Tua' yang terlihat seperti piksel-piksel yang menyatu. Ini adalah artefak pertamamu. ⚔️")
    add_item_to_inventory("Pedang Tua")
    
    chapter_one_corrupted_forest()

def chapter_one_corrupted_forest():
    display_text(f"{COLOR_NORMAL}Hutan Data di sekitarmu bergetar. Elara, si penyihir pixelated, menatapmu dengan mata yang tak stabil. 🧝‍♀️👾{COLOR_RESET}")
    display_text(f"{COLOR_WARNING}Elara: 'Dunia ini hancur, pengelana. Kamu adalah data baru yang masuk. Hati-hati dengan firewall.' 🤔{COLOR_RESET}")
    
    display_text(f"{COLOR_NORMAL}Tiba-tiba, sebuah 'Null-Void Wolf' muncul! 🐺🔊{COLOR_RESET}")
    decrease_sanity(10)
    
    options = ["Lawan dengan Pedang Tua ⚔️", "Coba 'Debug' Makhluk itu (Arithmetic) 🧠", "Lari Menghindar 🏃"]
    choice = get_player_choice(options)
    
    if choice == "1":
        roll = random.randint(1, 10)
        display_text(f"Kamu menyerang... [Dadu: {roll}]")
        if roll > 5:
            display_text(f"{COLOR_SUCCESS}Berhasil! Serigala itu hancur menjadi kode. ✨{COLOR_RESET}")
            add_item_to_inventory("Data Fragment A")
        else:
            display_text(f"{COLOR_ERROR}Gagal! Serigala itu melukaimu. ⚡{COLOR_RESET}")
            decrease_sanity(20)
            add_corruption(15)
    
    elif choice == "2":
        display_text("Sistem Debugging: Masukkan hasil penjumlahan ini!")
        n1, n2 = random.randint(1, 15), random.randint(1, 15)
        ans = input(f"Berapakah {n1} + {n2}? ")
        if ans == str(n1 + n2):
            display_text(f"{COLOR_SUCCESS}KODE DITERIMA. Entitas dihapus. ✅{COLOR_RESET}")
            add_item_to_inventory("Source Code Fragment")
            game_state["has_source_code_fragment"] = True
        else:
            display_text(f"{COLOR_ERROR}KODE SALAH! ❌{COLOR_RESET}")
            add_corruption(20)
            decrease_sanity(10)
    else:
        add_corruption(10)

    display_text("Elara: 'Mari kita ke Kota Tanpa Nama.'")
    chapter_two_forgotten_city()

def chapter_two_forgotten_city():
    display_text(f"{COLOR_NORMAL}Kota ini tampak seperti memori yang rusak. 🏙️💀{COLOR_RESET}")
    display_text(f"{COLOR_WARNING}Elara: 'Bantu aku membuka Pintu Jantung Sistem ini.' 🗝️{COLOR_RESET}")
    
    options = ["Bantu Elara", "Selidiki Elara", "Gunakan Source Code (Jika ada)"]
    choice = get_player_choice(options)
    
    if choice == "1":
        display_text(f"{COLOR_ERROR}Elara: 'Terima kasih! Sekarang tubuhmu milikku!' 🦠{COLOR_RESET}")
        decrease_sanity(30)
        final_battle(betrayed=True)
    elif choice == "2":
        display_text(f"{COLOR_ERROR}Kamu menyadari Elara adalah VIRUS! 😱{COLOR_RESET}")
        final_battle(betrayed=False)
    elif choice == "3":
        if game_state["has_source_code_fragment"]:
            display_text(f"{COLOR_SUCCESS}Cahaya putih menghapus kegelapan. Elara menjerit! ✨{COLOR_RESET}")
            game_state["elara_defeated"] = True
            chapter_three_endings()
        else:
            display_text("Kamu tidak punya Source Code.")
            chapter_two_forgotten_city()

def final_battle(betrayed):
    if betrayed: add_corruption(30)
    options = ["Serang ⚔️", "Hack Sistem 💻", "Bujuk Elara 🗣️"]
    choice = get_player_choice(options)
    if choice == "1":
        if random.randint(1, 10) > 6: game_state["elara_defeated"] = True
        else: decrease_sanity(40)
    elif choice == "2":
        if random.randint(1, 10) > 7: game_state["has_source_code_fragment"] = True
        else: decrease_sanity(25)
    chapter_three_endings()

def chapter_three_endings():
    display_text(f"{COLOR_WARNING}--- MENGANALISIS INTEGRITAS DATA ---{COLOR_RESET}", sanity_check=False)
    time.sleep(2)

    if game_state["sanity"] <= 0:
        game_over("ERROR: USER_BRAIN_CORRUPTED. Kamu kehilangan kesadaran dan menjadi bagian dari latar belakang statis game ini.")
    elif game_state["corruption"] >= 80:
        game_over("CRITICAL: DATA_OVERWRITE. Tubuhmu sepenuhnya terbuat dari kode korup. Kamu adalah Raja Glitch baru yang akan menghantui setiap user yang login.")
    elif game_state["elara_defeated"] and game_state["has_source_code_fragment"]:
        display_text("TRUE ENDING: [SYSTEM RECOVERY COMPLETE]. Kamu menghapus virus Elara dan terbangun di kamarmu. Di layar monitor tertulis: 'Terima kasih, User.'", sanity_check=False)
    elif game_state["elara_defeated"]:
        display_text("NEUTRAL ENDING: Kamu mengalahkan Elara, tapi sistem tetap rusak. Kamu terjebak sebagai penjaga tunggal dalam kekosongan digital ini.", sanity_check=False)
    else:
        game_over("BAD ENDING: Elara telah mengunggah dirinya ke dalam kesadaranmu. Kamu hanyalah sebuah program yang berjalan di bawah kendalinya.")


def game_utama():
    print("--- MEMULAI PETUALANGAN DIGITAL ---")
    
    prolog() # Memulai cerita dari prolog

if __name__ == "__main__":
    game_utama()