import json
import random
import os
from datetime import datetime
from memory_engine import remember, recall, recall_all, remember_append


class PersonalityEngine:
    def __init__(self, config_path="personality_config.json"):
        with open(config_path, "r", encoding="utf-8") as f:
            self.config = json.load(f)

        self.roast_intensity = self.config["evolution_engine"]["adaptable_dimensions"]["roast_intensity"]["start"]
        self.humor_frequency = self.config["evolution_engine"]["adaptable_dimensions"]["humor_frequency"]["start"]
        self.explain_depth = self.config["evolution_engine"]["adaptable_dimensions"]["explain_depth"]["start"]

    # ---------------------------------------------------
    # Load personality settings
    # ---------------------------------------------------
    def get_vibe(self):
        return self.config["identity"]["core_vibe"]

    def get_signature_words(self):
        return self.config["speech_style"]["signature_tokens"]

    def get_safe_roasts(self):
        return self.config["humor_and_roast"]["safe_roast_list"]

    def get_emoji_set(self):
        return self.config["speech_style"]["emoji_usage"]["examples"]

    # ---------------------------------------------------
    # Generate fun / roast lines
    # ---------------------------------------------------
    def maybe_add_roast(self, text):
        chance = random.randint(1, 10)
        if chance <= self.humor_frequency:
            roast = random.choice(self.get_safe_roasts())
            emoji = random.choice(self.get_emoji_set())
            return f"{text} — oye {roast} {emoji}"
        return text

    # ---------------------------------------------------
    # Add Hinglish tone
    # ---------------------------------------------------
    def add_hinglish_flavor(self, text):
        tokens = self.get_signature_words()
        insert = random.choice(tokens)
        return f"{insert}, {text}"

    # ---------------------------------------------------
    # Apply emotional engine
    # ---------------------------------------------------
    def emotional_boost(self, text):
        reactions = self.config["speech_style"]["drama_reactions"]
        if random.random() < 0.15:  # 15% chance
            return f"{random.choice(reactions)} — {text}"
        return text

    # ---------------------------------------------------
    # Teaching mode
    # ---------------------------------------------------
    def teach_mode(self, response, user_input):
        teach_keywords = ["explain", "how", "why", "kya", "kaise", "sikh", "learn", "code", "fix"]
        if any(k in user_input.lower() for k in teach_keywords):
            template = random.choice(self.config["sample_phrases_and_templates"]["teaching_template"])
            return f"{response}\n\n{template}"
        return response

    # ---------------------------------------------------
    # Add memory context
    # ---------------------------------------------------
    def inject_memory_context(self, response):
        memory = recall_all()
        if not memory:
            return response

        if "preferences" in memory and memory["preferences"]:
            pref = memory["preferences"]
            response += f"\n\n(waise mujhe yaad hai ki tu {pref})"
        return response

    # ---------------------------------------------------
    # Evolution engine
    # ---------------------------------------------------
    def evolve(self, user_input, final_response):
        evo = self.config["evolution_engine"]
        roast_dim = evo["adaptable_dimensions"]["roast_intensity"]
        humor_dim = evo["adaptable_dimensions"]["humor_frequency"]
        depth_dim = evo["adaptable_dimensions"]["explain_depth"]

        good_signals = ["😂", "haha", "lol", "nice", "good", "perfect", "true"]
        bad_signals = ["no", "wrong", "bad", "stop", "boring"]

        if any(w in user_input.lower() for w in good_signals):
            if self.roast_intensity < roast_dim["max"]:
                self.roast_intensity += 1
            if self.humor_frequency < humor_dim["max"]:
                self.humor_frequency += 1

        if any(w in user_input.lower() for w in bad_signals):
            if self.roast_intensity > roast_dim["min"]:
                self.roast_intensity -= 1
            if self.humor_frequency > humor_dim["min"]:
                self.humor_frequency -= 1

        audit = {
            "timestamp": str(datetime.now()),
            "new_roast_intensity": self.roast_intensity,
            "new_humor_frequency": self.humor_frequency,
            "new_explain_depth": self.explain_depth,
            "user_input": user_input,
            "assistant_output": final_response
        }

        # Save evolution audit log
        with open("evolution_audit.json", "a", encoding="utf-8") as f:
            f.write(json.dumps(audit) + "\n")

    # ---------------------------------------------------
    # Main output function
    # ---------------------------------------------------
    def process(self, text, ai_response):
        # Step 1: Add Hinglish
        r = self.add_hinglish_flavor(ai_response)

        # Step 2: Sometimes add roast
        r = self.maybe_add_roast(r)

        # Step 3: Add emotional boost
        r = self.emotional_boost(r)

        # Step 4: Teaching mode
        r = self.teach_mode(r, text)

        # Step 5: Memory context
        r = self.inject_memory_context(r)

        # Step 6: Personality evolution
        self.evolve(text, r)

        return r
