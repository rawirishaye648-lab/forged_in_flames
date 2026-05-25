import random
import uuid
import time

# =====================================================================
# MODULE 1: GLOBAL GEOGRAPHY & ELEMENTAL DATABASES (Non-Copyrighted)
# =====================================================================
class NaturalBiome:
    def __init__(self, name, parent_biome, min_temp, min_humidity, element_type):
        self.name = name
        self.parent_biome = parent_biome  # If this is a sub-biome, it links to a main one
        self.temperature = min_temp
        self.humidity = min_humidity
        self.element = element_type

# The 6 Main Biomes and 5 Sub-Biomes Matrix cooked up by the designer
BIOME_REGISTRY = [
    # --- 6 MAIN BIOMES ---
    NaturalBiome("Volcanic Crags", None, 1.5, 0.0, "Lava"),
    NaturalBiome("Glacial Spires", None, -1.2, 0.4, "Frost"),
    NaturalBiome("Sunken Trenches", None, 0.2, 1.8, "Water"),
    NaturalBiome("Scorched Dunes", None, 2.0, 0.0, "Solar"),
    NaturalBiome("Whispering Woods", None, 0.6, 0.8, "Shadow"),
    NaturalBiome("Primordial Peaks", None, 0.0, 0.2, "Earth"),
    
    # --- 5 SUB-BIOMES (Nested inside parents) ---
    NaturalBiome("Ashfields", "Volcanic Crags", 1.2, 0.1, "Smoke"),
    NaturalBiome("Frozen Abyss", "Glacial Spires", -1.5, 0.5, "Void Frost"),
    NaturalBiome("Coral Graveyards", "Sunken Trenches", 0.4, 1.9, "Abyssal Life"),
    NaturalBiome("Oasis Outpost", "Scorched Dunes", 1.0, 0.5, "Rejuvenation"),
    NaturalBiome("Fungal Hollows", "Whispering Woods", 0.5, 1.2, "Spore Toxins")
]

RACIAL_VARIANTS = {
    "drowned": {"name": "Drowned Zombified", "native_biome": "Sunken Trenches", "passives": ["Trident Mastery"], "buffs": "Hydric Agility (Speed III in Water)"},
    "husk": {"name": "Desert Husk", "native_biome": "Scorched Dunes", "passives": ["Hunger Strike"], "buffs": "Solar Fortitude (+5 Hearts in Sun)"},
    "stray": {"name": "Glacial Stray", "native_biome": "Glacial Spires", "passives": ["Slowness Arrows"], "buffs": "Hypothermia Aura (Slows Foes)"}
}

MONSTER_DIALECT = {
    "attack": ["Sutoraiki!", "Ataka!"],
    "kill": ["Ubyvat'!", "Korosu!"],
    "player": ["Ningen", "Chelovek"]
}

GLOBAL_CHAT_TRANSLATIONS = {
    "watch out!": {"es": "¡cuidado!", "ja": "気をつけて！", "ru": "осторожно!"},
    "i need help!": {"es": "¡necesito ayuda!", "ja": "助けて！", "ru": "мне нужна помощь!"}
}

class WorldGenerationEngine:
    """Simulates Minecraft's natural noise loops to dynamically generate your biomes."""
    @staticmethod
    def generate_biome_at_coordinates(x, z):
        # Pseudo-noise map formula mapping coordinates to climate data
        pseudo_temp = (x % 30) / 10.0 - 1.0
        pseudo_humidity = (z % 20) / 10.0
        
        best_match = BIOME_REGISTRY[0]
        smallest_difference = 999.0
        
        # Math filter loop: Finds the closest biome match
        for biome in BIOME_REGISTRY:
            diff = abs(biome.temperature - pseudo_temp) + abs(biome.humidity - pseudo_humidity)
            if diff < smallest_difference:
                smallest_difference = diff
                best_match = biome
                
        return best_match

# =====================================================================
# MODULE 2: PLAYER DATA, PLAYABLE MOB CLASSES, & SKILL FUSION
# =====================================================================
class PlayerSkill:
    def __init__(self, name, element, description):
        self.name = name
        self.element = element
        self.description = description

class ForgedPlayer:
    def __init__(self, username, selected_race, subclass):
        self.username = username
        self.level = 1
        self.xp = 0
        self.skill_points = 0
        self.unlocked_skills = []
        self.language = random.choice(["en", "es", "ja"]) # Simulated cross-play countries
        self.current_location = (0, 0)
        
        # Playable Mob Class values
        self.mob_race = selected_race
        self.subclass = subclass
        
        print(f"🎮 [SPAWN] {username} was born into the world as a {selected_race} ({subclass}) from region code: [{self.language.upper()}]")

    def gain_xp(self, amount, basic_skill_pool):
        self.xp += amount
        if self.xp >= self.level * 100:
            self.xp -= (self.level * 100)
            self.level += 1
            print(f"✨ Level Up! {self.username} reached Level {self.level}!")
            
            # Milestone unlock rule (every 5 levels)
            if self.level % 5 == 0:
                self.skill_points += 1
                new_skill = random.choice(basic_skill_pool)
                self.unlocked_skills.append(new_skill)
                print(f"🔥 MILESTONE! Level {self.level} unlocked a Skill Slot: {new_skill.name}")

    def fuse_skills(self):
        if len(self.unlocked_skills) >= 2:
            s1 = self.unlocked_skills.pop(0)
            s2 = self.unlocked_skills.pop(0)
            print(f"\n🔮 [FORGE ANVIL] Placing {s1.name} and {s2.name} into the elemental forge...")
            
            fused = PlayerSkill("🌋 MAGMA CRUSH", "Magma", "Creates volcanic shockwaves that completely melt enemy armor.")
            self.unlocked_skills.append(fused)
            print(f"👑 SUCCESSFUL FUSION! New Power Acquired: {fused.name} -> {fused.description}")

# =====================================================================
# MODULE 3: EVOLVING NEMESIS RIVAL & GEOPOLITICAL AI
# =====================================================================
class EvolvingRival:
    def __init__(self, mob_type, name_tag):
        self.id = mob_type.lower()
        self.title = f"{mob_type.capitalize()} Warlord {name_tag} (ID: #{str(uuid.uuid4())[:4]})"
        self.traits = ["Basic Aggression AI", "Increased Follow Range"]
        self.is_grieving = False
        self.radius_claim = 30

    def roll_trait_theft(self, victim_type):
        """Your rare 15% trait-theft mechanic triggered during mob-on-mob battles."""
        if random.random() < 0.15: 
            stolen = RACIAL_VARIANTS.get(victim_type.lower(), {}).get("buffs", "Savage Strength")
            if stolen not in self.traits:
                self.traits.append(stolen)
                print(f"🧬 [GENE THEFT] {self.title} won a fight against a wild {victim_type} and stole: {stolen}!")
                return True
        return False

    def check_elemental_buff(self, active_biome):
        """Checks natural landscape coordinates to trigger environmental element boosts."""
        native_map = {"drowned": "Sunken Trenches", "husk": "Scorched Dunes", "stray": "Glacial Spires"}
        
        # Boost triggers if they match the main biome or its nested sub-biome
        if native_map.get(self.id, "") == active_biome.name or native_map.get(self.id, "") == active_biome.parent_biome:
            if "Elemental Overdrive Status" not in self.traits:
                print(f"🌟 [ENVIRONMENTAL POWER-UP] {self.title} stepped into its element! Buff Activated: {active_biome.element} Mastery")
                self.traits.append("Elemental Overdrive Status")
        else:
            if "Elemental Overdrive Status" in self.traits:
                self.traits.remove("Elemental Overdrive Status")

# =====================================================================
# MODULE 4: TRANSLATION ENGINES, REFUGEES, & BOSS LOGIC
# =====================================================================
class ServerNetworkManager:
    def __init__(self):
        self.players = {}

    def process_chat(self, sender_name, message, system_type="player"):
        print(f"\n💬 [RAW CHAT] {sender_name}: \"{message}\"")
        
        for name, obj in self.players.items():
            if name == sender_name:
                continue 
                
            if system_type == "warlord":
                print(f"   🌐 Translate to {name} ({obj.language.upper()}): [DECODED MONSTER DIALECT] 'We will break your walls!'")
            else:
                trans = GLOBAL_CHAT_TRANSLATIONS.get(message.lower(), {}).get(obj.language, message)
                print(f"   🌐 Translate to {name} ({obj.language.upper()}): \"{trans}\"")

    def handle_warlord_politics(self, r1, r2):
        if r1.is_grieving:
            print(f"\n🚩 [FACTION BACKSTAB] Warlord {r2.title} senses weakness in the grieving {r1.title}!")
            print(f"⚔️ Alliances severed! A surprise border skirmish occurred. 15 blocks of land stolen!")
            r1.radius_claim -= 15
            r2.radius_claim += 15

    def check_villager_performance(self):
        professions = ["Weaponsmith", "Farmer", "Slacker Bandit"]
        chosen_prof = random.choice(professions)
        print(f"\n🔔 [REFUGEE ARRIVED] A wandering villager seeks protection. Profession: {chosen_prof}")
        if chosen_prof == "Slacker Bandit":
            print("🥾 PERFORMANCE REVIEW FAILED: You caught them doing nothing and banished them from your base!")
        else:
            print("🏡 PERFORMANCE REVIEW PASSED: Accepted! They started working. Your territory claim grew (+10 Radius).")

class ProgressiveBoss:
    def __init__(self, tier_number):
        self.tier = tier_number
        self.health = 500 * (tier_number * 1.5)
        self.boss_data = self._get_boss_data()

    def _get_boss_data(self):
        if self.tier == 1:
            return {"name": "Iron Golem Prime", "loot": "Titanium Core Shield", "element": "Earth"}
        elif self.tier == 2:
            return {"name": "Greedy Piglin Mutant", "loot": "Molten Lava Cleaver", "element": "Lava/Gold"}
        elif self.tier == 50:
            return {"name": "Revived Dragon Warlord", "loot": "Ender-Void Wings", "element": "Void Catalyst"}
        else:
            return {"name": f"Elemental Behemoth #{self.tier}", "loot": "Ancient Core Shard", "element": "Prismatic"}

# =====================================================================
# THE FINAL FUSED ENGINE EXECUTION 🏁
# =====================================================================
if __name__ == "__main__":
    print("===============================================================")
    print("🔥 WELCOME TO THE COMPLETE 'FORGED IN FLAMES' GAME ENGINE v1.2 🔥")
    print("===============================================================\n")
    
    server = ServerNetworkManager()
    world_gen = WorldGenerationEngine()
    skills_database = [PlayerSkill("Fireball", "Fire", "Flames"), PlayerSkill("Earthquake", "Earth", "Stun")]
    
    # 1. Spawn cross-play players into specific Mob Classes
    server.players["Steve_USA"] = ForgedPlayer("Steve_USA", "Zombie", "Brawler")
    server.players["Carlos_Spain"] = ForgedPlayer("Carlos_Spain", "Piglin", "Mercenary")
    
    # 2. Natural Generation: Walk map coordinates to trigger environmental rules
    print("\n🗺️ [GENERATION CHECK] Players exploring coordinate grid...")
    biome_point_a = world_gen.generate_biome_at_coordinates(15, 45)
    print(f"📍 Coordinates (15, 45) naturally generated: **{biome_point_a.name}** [Element: {biome_point_a.element}]")
    if biome_point_a.parent_biome:
        print(f"   -> Sub-Biome note: Nested safely within parent zone: {biome_point_a.parent_biome}")
        
    # 3. Spawn Warlords and update environmental element metrics
    r1 = EvolvingRival("husk", "Malek")
    r2 = EvolvingRival("drowned", "Karkas")
    r1.check_elemental_buff(biome_point_a)
    
    # 4. Universal Live Translation Engine Check
    server.process_chat("Steve_USA", "Watch out!")
    
    # 5. Level Up grinding loop up to the Milestones for Skill Fusion Forging
    print("\n*Slaying monsters to accumulate power shards...*")
    server.players["Steve_USA"].gain_xp(500, skills_database)
    server.players["Steve_USA"].gain_xp(600, skills_database)
    server.players["Steve_USA"].fuse_skills()
    
    # 6. Evolving Rivals hunting other sub-races to roll that rare 15% gene-theft
    stolen = False
    while not stolen:
        stolen = r1.roll_trait_theft("stray")
        
    # 7. Geopolitics & Betrayals triggered by grief states
    r1.is_grieving = True
    server.handle_warlord_politics(r1, r2)
    
    # 8. Enemy threat dispatch system utilizing the Monster Dialect
    server.process_chat(f"{r1.title}", f"{MONSTER_DIALECT['attack'][1]} {MONSTER_DIALECT['player'][0]}!", system_type="warlord")
    
    # 9. Settlement management check for wandering refugees
    server.check_villager_performance()
    
    # 10. The 50-Boss progression tracker assessment
    b1 = ProgressiveBoss(1)
    b50 = ProgressiveBoss(50)
    print(f"\n☠️ [BOSS ENCOUNTER TIER 1] {b1.boss_data['name']} | HP: {b1.health} | Drop Reward: {b1.boss_data['loot']}")
    print(f"👑 [MAX ENDGAME TIER 50] {b50.boss_data['name']} | HP: {b50.health} | Drop Reward: {b50.boss_data['loot']}")
    
    print("\n===============================================================")
    print("🔥 BLUEPRINT RUN COMPLETE - SYSTEM INTEGRITY 100% SECURE 🔥")
    print("===============================================================")
