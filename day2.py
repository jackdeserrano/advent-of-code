instruction = "ygrvvrygryygggroogvyvygyryvvrygyvorooovggrovvyggyooggyvygrygyryoyygryryrygogrorygyrgygogvrggrogyyvgorggoggrryrrgrgyyrrogyrygryyvyyrygvoroyyrrygryyooyrygyyryoyvgyyrvgvrygggvyoggvgyogrvgyyvvgoygyggvrgvvrryyyggyryvyvovyggroyryyyogrryygygyrgyyvgvggggrvyorrrvyyygoryrgogyyyrryyoyoyvryoyooyrgyoorrggyggyyoggyoggogvyggrgoovyygyrygoygygyvvrgrrvrgrgrvgvyoyygrogovryygoygygvyggggrvyrgrgggyyryryyyyryvygrgrrorgoyyrorvgygggoryyoyrryrggyvoggrrgyyoyggoyyyyorrgoygoogyryrvryvggygrgrrggyyrrgorygrgyyyyvyvrryrogyvgrvvryggvgyogryyvoggvyyryrgorrorryrgrrgvygorrrvyrgyyoyyogyyoggvyvgrgoovrryrrrroyoygyygvvgrvyorrgvgyvyvgyrrrryrgyogyogyoyryvyoyvyryyggorryrrvygyvyyygroygrvggyrrgyvyyrrrgvrrggyyvggvgrorrryorvrgrgyvryoorygoygoyyrvvgryyyryyryggvvvrrvgogyryorogrgrrrrryoygyyyrrgrryyyvvgvrorgyvgyvyogryryyrvgyyrgyovygyvrgryggggyggyyrgggggoyyyygrrgryryyyvryorygyvvgrgrgvgogyygyvyryryyogggryyrrygygyygvgrryvorryoygyooryorrrgoyyyvoyyvgvryygrygvoygvyryyvyygggyvoorgogygyrorvvrrrryryggyyogrvvr"

pattern = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

position = 0
distance = 0

for w in instruction:
    next = pattern[w]
    distance += (next - position - 1) % 6 + 1
    position = next

print(distance)

# now enumerate the colours "r": 0, "v": 1, "b": 2, "g": 3, 
# "y": 4, "o": 5. then the best rearrangment of the instruction
# looks like -"r"--"v"--"b"--"g"--"y"--"o"- and the distance it
# gives is 6 * len(instruction) subtract the "largest" colour
# in terms of the enumeration. since there's an "o", we subtract
# 5.

print(6 * len(instruction) - 5)

