import random

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Pokemon Combat Simulator", page_icon="⚔️", layout="wide")
st.title("⚔️ Pokemon Combat Simulator")

# ---------------------------------------------------------------------------
# API fetch functions (all cached)
# ---------------------------------------------------------------------------
BASE_URL = "https://pokeapi.co/api/v2"


@st.cache_data
def fetch_pokemon(name: str) -> dict | None:
    """Fetch Pokemon data from the PokeAPI. Returns None on error."""
    try:
        response = requests.get(f"{BASE_URL}/pokemon/{name.lower().strip()}")
        if response.status_code != 200:
            return None
        return response.json()
    except requests.exceptions.RequestException:
        return None


@st.cache_data
def fetch_move(move_name: str) -> dict | None:
    """Fetch move details from the PokeAPI. Returns None on error."""
    try:
        response = requests.get(f"{BASE_URL}/move/{move_name}")
        if response.status_code != 200:
            return None
        return response.json()
    except requests.exceptions.RequestException:
        return None


@st.cache_data
def fetch_type_effectiveness(move_type: str) -> dict | None:
    """Fetch type damage relations from the PokeAPI. Returns None on error."""
    try:
        response = requests.get(f"{BASE_URL}/type/{move_type}")
        if response.status_code != 200:
            return None
        data = response.json()
        dr = data["damage_relations"]
        return {
            "double_damage_to": [t["name"] for t in dr["double_damage_to"]],
            "half_damage_to": [t["name"] for t in dr["half_damage_to"]],
            "no_damage_to": [t["name"] for t in dr["no_damage_to"]],
        }
    except requests.exceptions.RequestException:
        return None


@st.cache_data
def get_pokemon_list() -> list[str]:
    """Fetch the first 151 Pokemon names for the selectbox."""
    try:
        response = requests.get(f"{BASE_URL}/pokemon?limit=151")
        if response.status_code != 200:
            return []
        data = response.json()
        return [p["name"] for p in data["results"]]
    except requests.exceptions.RequestException:
        return []


# ---------------------------------------------------------------------------
# Helper: parse Pokemon data
# ---------------------------------------------------------------------------
def parse_pokemon(data: dict) -> dict:
    """Extract useful fields from raw Pokemon API data."""
    stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
    return {
        "name": data["name"],
        "sprite": data["sprites"]["front_default"],
        "types": [t["type"]["name"] for t in data["types"]],
        "stats": stats,
        "moves": [m["move"]["name"] for m in data["moves"]],
    }


# ---------------------------------------------------------------------------
# Helper: get damaging moves for a Pokemon
# ---------------------------------------------------------------------------
@st.cache_data
def get_damaging_moves(move_names: tuple[str, ...]) -> list[dict]:
    """Fetch move details and return only damaging moves (power > 0)."""
    damaging = []
    for name in move_names:
        move_data = fetch_move(name)
        if move_data and move_data.get("power") and move_data["power"] > 0:
            damaging.append({
                "name": name,
                "power": move_data["power"],
                "accuracy": move_data["accuracy"] or 100,
                "type": move_data["type"]["name"],
                "damage_class": move_data["damage_class"]["name"],
            })
    return damaging


# ---------------------------------------------------------------------------
# Combat logic
# ---------------------------------------------------------------------------
def calculate_effectiveness(move_type: str, defender_types: tuple[str, ...]) -> float:
    """Calculate type effectiveness multiplier for dual-type defenders."""
    type_data = fetch_type_effectiveness(move_type)
    if type_data is None:
        return 1.0

    effectiveness = 1.0
    for defender_type in defender_types:
        if defender_type in type_data["double_damage_to"]:
            effectiveness *= 2.0
        elif defender_type in type_data["half_damage_to"]:
            effectiveness *= 0.5
        elif defender_type in type_data["no_damage_to"]:
            effectiveness *= 0.0
    return effectiveness


def calculate_damage(
    attacker_stats: dict,
    move: dict,
    defender_stats: dict,
    defender_types: tuple[str, ...],
) -> tuple[int, float, bool]:
    """Calculate damage for one attack. Returns (damage, effectiveness, hit)."""
    level = 50

    if move["damage_class"] == "physical":
        attack_stat = attacker_stats["attack"]
        defense_stat = defender_stats["defense"]
    else:
        attack_stat = attacker_stats["special-attack"]
        defense_stat = defender_stats["special-defense"]

    effectiveness = calculate_effectiveness(move["type"], defender_types)

    hit = random.random() < (move["accuracy"] / 100)
    if hit:
        damage = int(
            ((2 * level / 5 + 2) * move["power"] * (attack_stat / defense_stat) / 50 + 2)
            * effectiveness
        )
    else:
        damage = 0

    return damage, effectiveness, hit


def run_battle(
    pokemon1: dict, move1: dict, pokemon2: dict, move2: dict
) -> tuple[list[dict], list[dict], str]:
    """Run a full battle. Returns (battle_log, hp_history, winner_name)."""
    hp1 = pokemon1["stats"]["hp"]
    hp2 = pokemon2["stats"]["hp"]
    max_hp1 = hp1
    max_hp2 = hp2

    battle_log = []
    hp_history = [
        {"round": 0, "pokemon": pokemon1["name"], "hp": hp1},
        {"round": 0, "pokemon": pokemon2["name"], "hp": hp2},
    ]

    # Determine turn order by speed
    speed1 = pokemon1["stats"]["speed"]
    speed2 = pokemon2["stats"]["speed"]

    types1 = tuple(pokemon1["types"])
    types2 = tuple(pokemon2["types"])

    for round_num in range(1, 101):
        # Determine who goes first this round
        if speed1 > speed2:
            first, second = 1, 2
        elif speed2 > speed1:
            first, second = 2, 1
        else:
            first, second = random.choice([(1, 2), (2, 1)])

        for attacker_id in [first, second]:
            if attacker_id == 1:
                atk_name, atk_stats, atk_move = pokemon1["name"], pokemon1["stats"], move1
                def_name, def_stats, def_types = pokemon2["name"], pokemon2["stats"], types2
            else:
                atk_name, atk_stats, atk_move = pokemon2["name"], pokemon2["stats"], move2
                def_name, def_stats, def_types = pokemon1["name"], pokemon1["stats"], types1

            damage, effectiveness, hit = calculate_damage(
                atk_stats, atk_move, def_stats, def_types
            )

            # Apply damage
            if attacker_id == 1:
                hp2 = max(0, hp2 - damage)
                defender_hp = hp2
            else:
                hp1 = max(0, hp1 - damage)
                defender_hp = hp1

            # Build log entry
            if not hit:
                note = "Miss!"
            elif effectiveness >= 2.0:
                note = "Super effective!"
            elif effectiveness == 0.0:
                note = "No effect!"
            elif effectiveness <= 0.5:
                note = "Not very effective..."
            else:
                note = ""

            battle_log.append({
                "round": round_num,
                "attacker": atk_name,
                "move": atk_move["name"],
                "damage": damage,
                "defender": def_name,
                "defender_hp": defender_hp,
                "note": note,
            })

            # Check if defender fainted
            if defender_hp <= 0:
                hp_history.append({"round": round_num, "pokemon": pokemon1["name"], "hp": hp1})
                hp_history.append({"round": round_num, "pokemon": pokemon2["name"], "hp": hp2})
                winner = atk_name
                return battle_log, hp_history, winner

        # Record HP after each full round
        hp_history.append({"round": round_num, "pokemon": pokemon1["name"], "hp": hp1})
        hp_history.append({"round": round_num, "pokemon": pokemon2["name"], "hp": hp2})

    return battle_log, hp_history, "Draw"


# ---------------------------------------------------------------------------
# Section 1: Pokemon Selection
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("Choose Your Pokemon")

pokemon_names = get_pokemon_list()
if not pokemon_names:
    st.error("Could not load Pokemon list from the API. Please try again later.")
    st.stop()

col1, col2 = st.columns(2)
with col1:
    name1 = st.selectbox("Pokemon 1", pokemon_names, index=24)  # pikachu
with col2:
    name2 = st.selectbox("Pokemon 2", pokemon_names, index=5)  # charizard

# Fetch Pokemon data
data1 = fetch_pokemon(name1)
data2 = fetch_pokemon(name2)

if data1 is None:
    st.error(f"Could not fetch data for **{name1}**. Check the name and try again.")
    st.stop()
if data2 is None:
    st.error(f"Could not fetch data for **{name2}**. Check the name and try again.")
    st.stop()

poke1 = parse_pokemon(data1)
poke2 = parse_pokemon(data2)

if name1 == name2:
    st.warning("Both players selected the same Pokemon — mirror match!")

# ---------------------------------------------------------------------------
# Section 2: Pokemon Display
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("Pokemon Overview")

col1, col2 = st.columns(2)

for col, poke in [(col1, poke1), (col2, poke2)]:
    with col:
        st.image(poke["sprite"], width=150)
        st.markdown(f"### {poke['name'].title()}")
        st.markdown(f"**Types:** {', '.join(t.title() for t in poke['types'])}")
        for stat_name, stat_val in poke["stats"].items():
            st.text(f"  {stat_name}: {stat_val}")

# ---------------------------------------------------------------------------
# Section 3: Move Selection
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("Select Moves")

col1, col2 = st.columns(2)

with col1:
    with st.spinner(f"Loading {poke1['name'].title()}'s moves..."):
        moves1 = get_damaging_moves(tuple(poke1["moves"]))
    if not moves1:
        st.error(f"No damaging moves found for {poke1['name'].title()}.")
        st.stop()
    move_names1 = [m["name"] for m in moves1]
    selected_move_name1 = st.selectbox(
        f"{poke1['name'].title()}'s move", move_names1, key="move1"
    )
    move1 = next(m for m in moves1 if m["name"] == selected_move_name1)
    st.markdown(
        f"**Power:** {move1['power']} · **Accuracy:** {move1['accuracy']}% · "
        f"**Type:** {move1['type'].title()} · **Class:** {move1['damage_class'].title()}"
    )

with col2:
    with st.spinner(f"Loading {poke2['name'].title()}'s moves..."):
        moves2 = get_damaging_moves(tuple(poke2["moves"]))
    if not moves2:
        st.error(f"No damaging moves found for {poke2['name'].title()}.")
        st.stop()
    move_names2 = [m["name"] for m in moves2]
    selected_move_name2 = st.selectbox(
        f"{poke2['name'].title()}'s move", move_names2, key="move2"
    )
    move2 = next(m for m in moves2 if m["name"] == selected_move_name2)
    st.markdown(
        f"**Power:** {move2['power']} · **Accuracy:** {move2['accuracy']}% · "
        f"**Type:** {move2['type'].title()} · **Class:** {move2['damage_class'].title()}"
    )

# ---------------------------------------------------------------------------
# Section 4: Stat Comparison Chart (pandas .melt())
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("Stat Comparison")

stat_df = pd.DataFrame([
    {"pokemon": poke1["name"].title(), **poke1["stats"]},
    {"pokemon": poke2["name"].title(), **poke2["stats"]},
])
melted = stat_df.melt(id_vars="pokemon", var_name="stat", value_name="value")

fig_stats = px.bar(
    melted,
    x="stat",
    y="value",
    color="pokemon",
    barmode="group",
    title="Base Stat Comparison",
    labels={"stat": "Stat", "value": "Value", "pokemon": "Pokemon"},
)
st.plotly_chart(fig_stats, use_container_width=True)

# ---------------------------------------------------------------------------
# Section 5: Combat Simulation + Section 6: HP Over Time
# ---------------------------------------------------------------------------
st.markdown("---")
st.subheader("Battle!")

if st.button("⚔️ Battle!", use_container_width=True, type="primary"):
    battle_log, hp_history, winner = run_battle(poke1, move1, poke2, move2)

    # Winner announcement
    if winner == "Draw":
        st.warning("The battle ended in a **draw** after 100 rounds!")
    else:
        st.success(f"🏆 **{winner.title()}** wins the battle!")

    # Battle log DataFrame (pandas requirement 2)
    log_df = pd.DataFrame(battle_log)
    st.markdown("#### Battle Log")
    st.dataframe(log_df, use_container_width=True, hide_index=True)

    # HP over time DataFrame (pandas requirement 3)
    hp_df = pd.DataFrame(hp_history)

    fig_hp = px.line(
        hp_df,
        x="round",
        y="hp",
        color="pokemon",
        markers=True,
        title="HP Over Time",
        labels={"round": "Round", "hp": "HP", "pokemon": "Pokemon"},
    )
    st.plotly_chart(fig_hp, use_container_width=True)
