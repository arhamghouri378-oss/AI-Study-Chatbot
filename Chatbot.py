import random

def robo_game():
    print("========================================")
    print("   🤖 ROBO-RESCUE MISSION (AI GAME) 🤖   ")
    print("========================================")
    name = input("Apne Robot ka naam rakhein: ")
    battery = 100
    print(f"\nMission Shuru! {name} ek khatarnak zameen par phans gaya hai.")
    print(f"Aapke paas {battery}% battery hai. Sahi faisle kar ke base camp tak pohnchein!\n")

    # Level 1: Rasta Chunna
    print("Level 1: Aapke samne 2 raste hain:")
    print("1. Andheri surang (Tunnel) - Chota rasta par khatarnak.")
    print("2. Pahari rasta (Mountain) - Lamba rasta par mehfooz.")
    choice1 = input("Kya chunein? (1 ya 2 likhein): ")

    if choice1 == "1":
        damage = random.randint(20, 40)
        battery -= damage
        print(f"\n⚠️ Surang mein pathar girne se {name} ko nuqsan hua! Battery {damage}% kam ho gayi.")
    else:
        battery -= 15
        print(f"\n✅ Pahari rasta mehfooz tha, sirf 15% battery kharch hui.")

    print(f"Bachi hui battery: {battery}%\n")

    # Level 2: AI Puzzle (Security Door)
    print("Level 2: Base camp ka darwaza band hai. AI Security ne ek sawal poocha hai:")
    code = random.randint(10, 50)
    print(f"Security AI: Agar robot ki speed {code} km/h hai, to 2 ghante mein kitna fasla tay karega?")
    ans = input("Jawab likhein: ")

    if ans == str(code * 2):
        print("\n🔓 Darwaza khul gaya! Aapka AI system bohat tez hai.")
    else:
        battery -= 30
        print(f"\n❌ Ghalat jawab! Darwaza torne mein 30% extra battery lag gayi. (Sahi jawab {code*2} tha)")

    # Final Result
    print("\n========================================")
    if battery > 0:
        print(f"🎉 MUBARAK HO! {name} {battery}% battery ke saath Base Camp pohnch gaya! YOU WIN!")
    else:
        print(f"🪫 GAME OVER! {name} ki battery khatam ho gayi. Dobara koshish karein!")
    print("========================================")

# Game chalane ke liye
robo_game()
  
