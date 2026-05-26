# These constant values encompass the multipliers that go into a type
# combination's damage output and input. STAB stands for Same Type
# Attack Bonus, applied when a combination's defensive typing matches
# its offensive attack type. The rest are for receiving supereffective,
# neutral, resisted, and immune damage, respectively. The current values
# match the calculations from main series games, but can be easily
# modified to apply to spinoffs. For example, Pokemon Go uses values of
# 1.2, 1.6, 1, 0.625, and 0.390625.
STAB_VALUE = 1.5
SE_VALUE = 2
NE_VALUE = 1
RE_VALUE = 0.5
IM_VALUE = 0

# A 2D array that holds the interactions between types. Columns
# represent the type on defense, and rows the type applying damage. See
# index_to_type for what column or row number converts to each type.
type_chart = [
    [NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, IM_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE],
    [NE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, SE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE],
    [NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE],
    [NE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, IM_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE],
    [NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE],
    [NE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE],
    [SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, RE_VALUE, RE_VALUE, SE_VALUE, IM_VALUE, NE_VALUE, SE_VALUE, SE_VALUE, RE_VALUE],
    [NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, IM_VALUE, SE_VALUE],
    [NE_VALUE, SE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, IM_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE],
    [NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE],
    [NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, IM_VALUE, RE_VALUE, NE_VALUE],
    [NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, RE_VALUE],
    [NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE],
    [IM_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE],
    [NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, IM_VALUE],
    [NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, RE_VALUE, NE_VALUE, RE_VALUE],
    [NE_VALUE, RE_VALUE, RE_VALUE, RE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, RE_VALUE, SE_VALUE],
    [NE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, NE_VALUE, SE_VALUE, SE_VALUE, RE_VALUE, NE_VALUE]
]


# Take the number representation of a type and return the name string.
def index_to_type(index: int) -> str:
    match index:
        case 0:
            type_string = "Normal";
        case 1:
            type_string = "Fire";
        case 2:
            type_string = "Water";
        case 3:
            type_string = "Electric";
        case 4:
            type_string = "Grass";
        case 5:
            type_string = "Ice";
        case 6:
            type_string = "Fighting";
        case 7:
            type_string = "Poison";
        case 8:
            type_string = "Ground";
        case 9:
            type_string = "Flying";
        case 10:
            type_string = "Psychic";
        case 11:
            type_string = "Bug";
        case 12:
            type_string = "Rock";
        case 13:
            type_string = "Ghost";
        case 14:
            type_string = "Dragon";
        case 15:
            type_string = "Dark";
        case 16:
            type_string = "Steel";
        case 17:
            type_string = "Fairy";
        case _:
            type_string = "Error";

    return type_string
