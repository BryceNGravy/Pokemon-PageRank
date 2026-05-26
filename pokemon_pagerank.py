import type_values


# Class representing a grouping of up to three types - one or two
# defensive types and one attacking type.
class TypeCombination:
    # Create the combination based on the given types and interactions.
    def __init__(self, t_1: int, t_2: int, attack: int, chart: list[float]):
        self.type_1 = t_1
        self.type_2 = t_2
        self.type_attack = attack
        self.chart = chart

        # If the attacking type matches a defensive type, damage
        # calculation is impacted.
        self.is_stab = t_1 == attack or t_2 == attack

        # Variables used by the ranking algorithm.
        self.rank = 0
        self.win_list = []
        self.lose_list = []

    # Output the written names for the combination's type and its rank.
    def __str__(self):
        type_1_string = type_values.index_to_type(self.type_1)
        # Pokemon can't double up on the same type, so use a dash to
        # in the second type slot to represent a mono-type combination.
        if self.type_1 == self.type_2:
            type_2_string = "-"
        else:
            type_2_string = type_values.index_to_type(self.type_2)
        attack_string = type_values.index_to_type(self.type_attack)

        return f"{type_1_string}/{type_2_string}:{attack_string} ({self.rank})"


# Create a list containing all possible pairings of types and return it.
def build_combinations() -> list[TypeCombination]:
    combination_list = []

    for i in range(18):
        for j in range(i, 18):
            for k in range(18):
                type_damage_values = []
                for x in range(18):
                    # The defensive properties of both types are
                    # combined, but combinations of only one type keep
                    # the base value, not the value squared.
                    if i != j:
                        type_damage_values.append(type_values.type_chart[x][i]
                                                  * type_values.type_chart[x][j])
                    else:
                        type_damage_values.append(type_values.type_chart[x][i])

                new_combination = TypeCombination(i, j, k, type_damage_values)
                combination_list.append(new_combination)

    return combination_list


# Given two combinations, calculate which has the higher damage
# multiplier into the other (or if it's a tie), and return the result
# represented by an int.
def determine_winner(combination_1: TypeCombination,
                     combination_2: TypeCombination) -> int:
    combination_1_damage_out = combination_2.chart[combination_1.type_attack]
    if combination_1.is_stab:
        combination_1_damage_out *= type_values.STAB_VALUE

    combination_2_damage_out = combination_1.chart[combination_2.type_attack]
    if combination_2.is_stab:
        combination_2_damage_out *= type_values.STAB_VALUE

    if combination_1_damage_out > combination_2_damage_out:
        return 1
    elif combination_1_damage_out < combination_2_damage_out:
        return -1
    else:
        return 0


# Run the determine_winner comparison on every pair of combinations,
# and record the results in the objects.
def run_matchups(combination_list: list[TypeCombination]):
    combination_count = len(combination_list)
    
    for combination_1_index in range(combination_count):
        for combination_2_index in range(combination_1_index + 1,
                                         combination_count):
            result = determine_winner(combination_list[combination_1_index],
                                      combination_list[combination_2_index])

            match result:
                case 1:
                    combination_list[combination_1_index].win_list \
                        .append(combination_2_index)
                    combination_list[combination_2_index] \
                        .lose_list.append(combination_1_index)
                case -1:
                    combination_list[combination_2_index].win_list \
                        .append(combination_1_index)
                    combination_list[combination_1_index].lose_list \
                        .append(combination_2_index)
                # This represents the case of a tie, where
                # determine_winner returns 0.
                case _:
                    pass


# These values are used to stop the algorithm from running infinitely,
# either after reaching an acceptable result accuracy or number of runs.
MARGIN_OF_ERROR = 0
MAX_ITERATIONS = 100

# Assign a ranking to the given combinations using their wins and
# losses, including a weighting for the importance of a win/loss.
def apply_pagerank(combination_list: list[TypeCombination], iterations = 0):
    # Give each combination a default value based on the number of
    # combinations created on first run of the algorithm.
    if iterations == 0:
            for combination in combination_list:
                combination.rank = 1.0 / len(combination_list)

    # Start of a new run of the algorithm.
    iterations += 1
    new_ranks = []

    # For each win a combination has, get the losing combination's rank
    # divded by its number of losses to create a measure of "strength",
    # and store the sum of all such values for this combination.
    for combination_1 in combination_list:
        new_rank = 0
        for combination_2_win_index in range(len(combination_1.win_list)):
            combination_2_index = combination_1 \
                .win_list[combination_2_win_index]
            combination_2 = combination_list[combination_2_index]
            new_rank += combination_2.rank / len(combination_2.lose_list)

        new_ranks.append(new_rank)

    # Calculate how different the new results are from the previous
    # results, and then assign the new values to the combinations.
    # If the highest margin is zero, that means the values have
    # stabilized and won't change if run again!
    highest_margin = 0
    for combination_index in range(len(combination_list)):
        margin = abs(combination_list[combination_index].rank
                     / new_ranks[combination_index] - 1)
        if margin > highest_margin:
            highest_margin = margin
            
        combination_list[combination_index].rank = new_ranks[combination_index]

    # Apply the algorithm again if the ranking hasn't stabilized yet and
    # the run count hasn't maxed out yet.
    if highest_margin > MARGIN_OF_ERROR and iterations < MAX_ITERATIONS:
        apply_pagerank(combination_list, iterations)


# Take the combinations and organize them by their final ranking.
def finalize_rankings(combination_list: list[TypeCombination]):
    combination_list.sort(key=lambda combination: -combination.rank)

    # Normalize the rankings based on the highest ranked combination,
    # otherwise the written score will just appear arbitrary to users.
    for index in range(len(combination_list) - 1):
        combination_list[index + 1].rank /= combination_list[0].rank

    combination_list[0].rank = 1


# Output the final ranking to a text file.
def write_results(combination_list: list[TypeCombination]):
    with open("results.txt", "w") as results_file:
        for combo in combination_list:
            results_file.write(str(combo) + "\n")


# Use the above functions in tandem to calc and record results.
def main():
    combo_list = build_combinations()
    run_matchups(combo_list)
    apply_pagerank(combo_list)
    finalize_rankings(combo_list)
    write_results(combo_list)


if __name__ == "__main__":
    main()
