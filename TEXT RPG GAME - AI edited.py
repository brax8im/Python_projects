import random


# ═════════════════════════════════════════════════════════════
#                         CHARACTER
# ═════════════════════════════════════════════════════════════

class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.shield_active = False
        self.extra_power = False

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        if self.shield_active:
            amount = int(amount * 0.5)
            self.shield_active = False
            print("🛡️  Shield blocked 50% of the damage!")

        self.health -= amount

        if self.health < 0:
            self.health = 0

    def show_status(self):
        print(f"❤️  {self.name}: {self.health}/{self.max_health} HP")

    def attack(self, target):

        # Strength Potion
        if self.extra_power:
            damage = random.randint(
                self.attack_power - 5,
                self.attack_power + 3
            )

            damage += 5
            self.extra_power = False

        else:
            damage = random.randint(
                self.attack_power - 5,
                self.attack_power + 3
            )

        damage = max(1, damage)

        print()
        print(f"⚔️  {self.name} attacked {target.name}!")
        print(f"💥 Damage dealt: {damage}")

        target.take_damage(damage)


# ═════════════════════════════════════════════════════════════
#                           PLAYER
# ═════════════════════════════════════════════════════════════

class Player(Character):

    def __init__(self, name):
        super().__init__(name, health=100, attack_power=10)

        self.inventory = [
            "Health Potion",
            "Strength Potion",
            "Shield"
        ]

    def show_inventory(self):

        print()
        print("╔════════════════════════════════╗")
        print("║          🎒 INVENTORY          ║")
        print("╠════════════════════════════════╣")

        if not self.inventory:
            print("║        Inventory empty!       ║")
        else:
            for x, item in enumerate(self.inventory, 1):
                print(f"║  {x}. {item:<25} ║")

        print("╚════════════════════════════════╝")

        if not self.inventory:
            return None

        item_name = input("➤ Choose the item: ").strip().lower()

        # Find the actual item with correct capitalization
        for item in self.inventory:
            if item.lower() == item_name:
                return item

        return item_name

    def use_item(self, item_name):

        if item_name not in self.inventory:
            print("❌ You don't have this item!")
            return

        if item_name == "Health Potion":

            old_health = self.health

            self.health = min(
                self.max_health,
                self.health + 30
            )

            healed = self.health - old_health

            print()
            print("🧪 Health Potion used!")
            print(f"❤️  You recovered {healed} HP!")

        elif item_name == "Strength Potion":

            self.extra_power = True

            print()
            print("⚔️  Strength Potion used!")
            print("🔥 Your next attack gets +5 damage!")

        elif item_name == "Shield":

            self.shield_active = True

            print()
            print("🛡️  Shield activated!")
            print("🛡️  Your next incoming attack will deal 50% damage!")

        self.inventory.remove(item_name)


# ═════════════════════════════════════════════════════════════
#                            ENEMY
# ═════════════════════════════════════════════════════════════

class Enemy(Character):

    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)


class RWITIBA(Enemy):

    def __init__(self):
        super().__init__("RWITIBA", 40, 8)


class LAKHDAR_LBWASS(Enemy):

    def __init__(self):
        super().__init__("LAKHDAR LBWASS", 60, 10)


class ZWIRIKA(Enemy):

    def __init__(self):
        super().__init__("ZWIRIKA", 80, 12)


# ═════════════════════════════════════════════════════════════
#                            MAIN
# ═════════════════════════════════════════════════════════════

def main():

    print()
    print("╔══════════════════════════════════════════╗")
    print("║            ⚔️  TEXT RPG  ⚔️              ║")
    print("║          THE BATTLE BEGINS!              ║")
    print("╚══════════════════════════════════════════╝")
    print()

    player_name = input("🧙 Enter your character's name: ")

    player = Player(player_name)

    enemies = [
        RWITIBA(),
        LAKHDAR_LBWASS(),
        ZWIRIKA()
    ]

    # ══════════════════════════════════════════════════════════
    #                           BATTLE
    # ══════════════════════════════════════════════════════════

    def battle(player, enemy):

        print()
        print("╔══════════════════════════════════════════╗")
        print(f"║          ⚔️  BATTLE: {enemy.name:<17}   ║")
        print("╚══════════════════════════════════════════╝")

        while player.is_alive() and enemy.is_alive():

            print()
            print("──────────────────────────────────────────")

            player.show_status()
            enemy.show_status()

            print("──────────────────────────────────────────")

            print()
            print("╔══════════════════════════════════════════╗")
            print("║              YOUR TURN                   ║")
            print("╠══════════════════════════════════════════╣")
            print("║  ⚔️  1) Attack                          ║")
            print("║  🎒  2) Use Item                        ║")
            print("║  🏃  3) Run                             ║")
            print("╚══════════════════════════════════════════╝")

            action = input("➤ Choose an action: ")

            # ══════════════════════════════════════════════════
            # ATTACK
            # ══════════════════════════════════════════════════

            if action == "1":

                print()
                print("══════════════ ⚔️ ATTACK ══════════════")

                player.attack(enemy)

                if not enemy.is_alive():
                    break

                print()
                enemy.attack(player)

                if not player.is_alive():
                    break

            # ══════════════════════════════════════════════════
            # USE ITEM
            # ══════════════════════════════════════════════════

            elif action == "2":

                item_name = player.show_inventory()

                if item_name is None:
                    continue

                player.use_item(item_name)

                # Enemy gets a turn after using an item
                if not player.is_alive():
                    break

                print()
                print("══════════════ 👹 ENEMY TURN ══════════════")

                enemy.attack(player)

                if not player.is_alive():
                    break

            # ══════════════════════════════════════════════════
            # RUN
            # ══════════════════════════════════════════════════

            elif action == "3":

                print()
                print("🏃 You ran away!")
                return "FLED!"

            # ══════════════════════════════════════════════════
            # INVALID COMMAND
            # ══════════════════════════════════════════════════

            else:

                print()
                print("❌ That's a wrong command!")

        # ══════════════════════════════════════════════════════
        # BATTLE RESULT
        # ══════════════════════════════════════════════════════

        print()
        print("══════════════════════════════════════════")

        if not enemy.is_alive():

            player.show_status()
            enemy.show_status()

            print()
            print("╔══════════════════════════════════════════╗")
            print("║             🏆 VICTORY!                 ║")
            print("╚══════════════════════════════════════════╝")

            print(f"🎉 {player.name} defeated {enemy.name}!")

            return "WON!"

        elif not player.is_alive():

            player.show_status()
            enemy.show_status()

            print()
            print("╔══════════════════════════════════════════╗")
            print("║             💀 DEFEAT!                  ║")
            print("╚══════════════════════════════════════════╝")

            print(f"💀 {player.name} was defeated by {enemy.name}!")

            return "LOST!"


    # ══════════════════════════════════════════════════════════
    #                      ENEMY SEQUENCE
    # ══════════════════════════════════════════════════════════

    for enemy in enemies:

        result = battle(player, enemy)

        if result == "LOST!" or result == "FLED!":
            break

        # Player continues to next enemy
        if result == "WON!":

            print()
            print("══════════════════════════════════════════")
            print("⚔️  Prepare for the next enemy!")
            print("══════════════════════════════════════════")

    print()

    if player.is_alive():
        print("🏆 You survived the battle!")
    else:
        print("💀 Game Over!")

    print()
    print(f"Is {player.name} alive? {player.is_alive()}")


# ═════════════════════════════════════════════════════════════
#                            START
# ═════════════════════════════════════════════════════════════

if __name__ == '__main__':
    main()