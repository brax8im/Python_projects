
import random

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

        self.health -= amount
        if self.health < 0:
            self.health = 0

    def show_status(self):
        print(f"{self.name}: {self.health}/{self.max_health} HP")

    def attack(self, target):
        if self.extra_power:
            self.attack_power += 5
            self.extra_power = False

        damage = random.randint(self.attack_power - 5, self.attack_power + 3)
        damage = max(1, damage)
        print(f"{self.name} attacked {target.name} and the damage was {damage}!")
        target.take_damage(damage)

class Player(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=10)
        self.inventory = ["Health Potion", "Strength Potion", "Shield"]

    def show_inventory(self):
        print("*************************")
        print("Your inventory items are:")
        print("*************************")
        print(" - ".join(self.inventory))
        print()
        item_name = input("Choose the item you want to use: ").lower()
        return item_name

    def use_item(self, item_name):
        if item_name in self.inventory:
            if item_name == "health potion":
                self.health += 30
                if self.health > self.max_health:
                    self.health = self.max_health

            elif item_name == "strength potion":
                self.extra_power = True

            elif item_name == "shield":
                self.shield_active = True

            self.inventory.remove(item_name)
        else:
            print("You don't have this item!")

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









#TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST*TEST#





def main():

    player_name = input("Enter your character's name: ")
    player = Player(player_name)

    enemies = [RWITIBA(), LAKHDAR_LBWASS(), ZWIRIKA()]


    def battle(player, enemy):
        while player.is_alive() and enemy.is_alive():
            player.show_status()
            enemy.show_status()
            action = input("1) Attack  2) Use item  3) Run\n--> ")

            if action == "1":
                print("*********************")
                player.attack(enemy)
                print()

                if not enemy.is_alive():
                    break

                print("*********************")
                enemy.attack(player)
                print()
                print("---------------------")


            elif action == "2":
                item_name = player.show_inventory()
                player.use_item(item_name)

                if not enemy.is_alive():
                    break

                print("*********************")
                enemy.attack(player)
                print()
                print("---------------------")


            elif action == "3":
                print("You ran away!")
                return "FLED!"


            else:
                print("That's a wrong command!")



        if not enemy.is_alive():
            player.show_status()
            enemy.show_status()
            return "WON!"
        elif not player.is_alive():
            player.show_status()
            enemy.show_status()
            return "LOST!"


    for khona in enemies:
        enemy = khona
        result = battle(player, enemy)

        if result == "LOST!" or result == "FLED!":
            break



    print(player.is_alive())

if __name__ == '__main__':
    main()