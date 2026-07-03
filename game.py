import random
import json
import os

class NumberChallengeGame:
    def __init__(self):
        self.score_file = "high_scores.json"
        self.high_scores = self.load_high_scores()

    def load_high_scores(self):
        """Inasoma score za juu kutoka kwenye faili la JSON"""
        if os.path.exists(self.score_file):
            with open(self.score_file, "r") as file:
                return json.load(file)
        return {"Easy": None, "Medium": None, "Hard": None}

    def save_high_scores(self):
        """Inahifadhi score mpya kwenye faili"""
        with open(self.score_file, "w") as file:
            json.dump(self.high_scores, file, indent=4)

    def display_menu(self):
        """Inaonyesha menu kuu ya mchezo"""
        print("\n" + "="*40)
        print("🎯  WELCOME TO NUMBER CHALLENGE PRO  🎯")
        print("="*40)
        print("1. Anza Mchezo (Play)")
        print("2. Angalia Score za Juu (High Scores)")
        print("3. Toka (Exit)")
        print("="*40)

    def choose_difficulty(self):
        """Inamruhusu mchezaji kuchagua ugumu wa mchezo"""
        print("\n--- CHAGUA NGAZI YA UGUMU ---")
        print("1. Easy   (Namba 1-50, Ukomo: Majaribio 10)")
        print("2. Medium (Namba 1-100, Ukomo: Majaribio 7)")
        print("3. Hard   (Namba 1-200, Ukomo: Majaribio 5)")
        
        while True:
            chaguo = input("Ingiza chaguo lako (1-3): ").strip()
            if chaguo == '1':
                return "Easy", 50, 10
            elif chaguo == '2':
                return "Medium", 100, 7
            elif chaguo == '3':
                return "Hard", 200, 5
            print("❌ Chaguo si sahihi. Ingiza 1, 2, au 3.")

    def play_round(self):
        """Inaendesha raundi moja ya mchezo"""
        level_name, max_num, max_attempts = self.choose_difficulty()
        secret_number = random.randint(1, max_num)
        attempts = 0
        
        print(f"\n🚀 Umechagua: {level_name} Level!")
        print(f"Nimefikiria namba kati ya 1 na {max_num}. Una mwisho wa majaribio {max_attempts}!")

        while attempts < max_attempts:
            try:
                attempts += 1
                # Hapa inaonyesha jaribio la ngapi sasa hivi kati ya kiwango cha mwisho (mfano: 1/10)
                guess = int(input(f"\n[Jaribio la {attempts}/{max_attempts}] Ingiza namba yako: "))

                if guess < 1 or guess > max_num:
                    print(f"⚠️ Kumbuka: Namba ipo kati ya 1 na {max_num}!")
                    attempts -= 1  # Haipunguzi jaribio kama amekosea range
                    continue

                if guess < secret_number:
                    print("📉 Chini mno! (Too low)")
                elif guess > secret_number:
                    print("📈 Juu mno! (Too high)")
                else:
                    print(f"\n🎉 HONGERA SANA! Umepata namba kwa majaribio {attempts} kati ya {max_attempts}!")
                    self.update_high_score(level_name, attempts)
                    return
                
                # Onyo la karibu kushindwa
                if attempts == max_attempts - 1:
                    print("⚠️ TAHADHARI: Umebakiza jaribio MOJA tu la mwisho!")

            except ValueError:
                print("❌ Kosa! Tafadhali ingiza namba halisi (integers).")
                attempts -= 1  # Haipunguzi jaribio kama ameingiza herufi kimakosa
        
        # Mchezaji akifikisha ukomo wa majaribio bila kupata
        print(f"\n😢 GAME OVER! Umeshindwa kupata namba ndani ya majaribio {max_attempts}.")
        print(f"Namba iliyokuwa inatakiwa ni: {secret_number}")

    def update_high_score(self, level, attempts):
        """Inaangalia na ku-update kama mchezaji amevunja rekodi"""
        current_best = self.high_scores.get(level)
        if current_best is None or attempts < current_best:
            print(f"🏆 REKODI MPYA! Ndio score yako bora zaidi kwenye ngazi ya {level}!")
            self.high_scores[level] = attempts
            self.save_high_scores()

    def show_high_scores(self):
        """Inaonyesha rekodi zilizopo"""
        print("\n🏆 --- REKODI ZA JUU (HIGH SCORES) ---")
        print("Majaribio machache ndio ushindi mkubwa zaidi!")
        for level, score in self.high_scores.items():
            score_display = f"{score}/{'10' if level=='Easy' else '7' if level=='Medium' else '5'} majaribio" if score is not None else "Bado haijachezwa"
            print(f"- {level}: {score_display}")

    def start(self):
        """Inawasha injini kuu ya game"""
        while True:
            self.display_menu()
            chaguo = input("Chagua namba (1-3): ").strip()
            
            if chooser_clean := chaguo:
                if chooser_clean == '1':
                    self.play_round()
                elif chooser_clean == '2':
                    self.show_high_scores()
                elif chooser_clean == '3':
                    print("\nAsante kwa kucheza Number Challenge Pro! Kwa heri! 👋")
                    break
                else:
                    print("❌ Chaguo batili. Tafadhali chagua 1, 2, au 3.")

if __name__ == "__main__":
    game = NumberChallengeGame()
    game.start()