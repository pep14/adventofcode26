with open("input11.txt") as f:
    data = f.read()

instructions = []

ACC = 2026
ADD = MORETHAN = 1
SUB = LESSTHAN = 0

for line in data.split("\n"):
    words = line.split()
    instr = []

    match words[3]:
        case "+":
            instr.append(int(words[4]))
            instr.append(ADD)
        case "-":
            instr.append(int(words[2]))
            instr.append(SUB)
    
    if len(words) == 9:
        instr.append(int(words[8]))

        match words[7]:
            case "<":
                instr.append(LESSTHAN)
            case ">":
                instr.append(MORETHAN)
    
    instructions.append(instr)


def part1(acc):
    for instr in instructions:
        if len(instr) == 4:
            v, op, cond, comp = instr

            if comp == LESSTHAN:
                if acc >= cond: continue
            if comp == MORETHAN:
                if acc <= cond: continue
        else:   
            v, op = instr

        if op == SUB:
            acc = v - acc
        if op == ADD:
            acc = acc + v
    
    return acc


def part2(acc):
    ivs = [(acc, acc)]

    for instr in reversed(instructions):
        new_ivs = []

        for low, high in ivs:
            if len(instr) == 4:
                v, op, cond, comp = instr

                #  if instruction was skipped
                if comp == LESSTHAN and high >= cond:
                    if cond > low:
                        new_ivs.append((cond, high))
                    else:
                        new_ivs.append((low, high))
                if comp == MORETHAN and low <= cond:
                    if cond < high:
                        new_ivs.append((low, cond))
                    else:
                        new_ivs.append((low, high))

                #  if instruction wasnt skipped
                if op == SUB:
                    prev_low = v - high
                    prev_high = v - low
                if op == ADD:
                    prev_low = low - v
                    prev_high = high - v

                if comp == LESSTHAN and cond - 1 < prev_high:
                    prev_high = cond - 1
                if comp == MORETHAN and cond + 1 > prev_low:
                    prev_low = cond + 1

                if prev_low <= prev_high:
                    new_ivs.append((prev_low, prev_high))
            else:
                v, op = instr

                if op == ADD:
                    new_ivs.append((low - v, high - v))
                if op == SUB:
                    new_ivs.append((v - high, v - low))
            
        new_ivs.sort()
        ivs = []

        #  merging intervals
        for low, high in new_ivs:
            if ivs and low <= ivs[-1][1] + 1:
                prev_low, prev_high = ivs[-1]

                if high > prev_high:
                    ivs[-1] = (prev_low, high)
            else:
                ivs.append((low, high))

    return sum(high - low + 1 for low, high in ivs)


print("part 1: %s\npart 2: %s" % (part1(ACC), part2(ACC)))
