import json
import sys
import cfg_utils


def form_blocks(instrs):

    blocks = []
    current_block = []
    block_count = 0
    block_name = f"b{block_count}"

    for instr in instrs:

        if "label" in instr:
            if current_block:
                blocks.append((block_name, current_block))
                block_count += 1
            block_name = instr["label"]
            current_block = []

        current_block.append(instr)


        if "op" in instr and instr["op"] in ("jmp", "br", "ret"):
            blocks.append((block_name, current_block))
            block_count += 1
            block_name = f"b{block_count}"
            current_block = []

    if current_block:
        blocks.append((block_name, current_block))

    return blocks


def get_cfg(blocks):

    cfg = {}
    for i, (name, instrs) in enumerate(blocks):
        succs = []

        if instrs and "op" in instrs[-1]:
            last = instrs[-1]
            if last["op"] == "br":
                succs.extend(last["labels"])
            elif last["op"] == "jmp":
                succs.append(last["labels"][0])
            elif last["op"] == "ret":
                succs = []
            else:
                if i + 1 < len(blocks):
                    succs.append(blocks[i + 1][0])
        else:
            if i + 1 < len(blocks):
                succs.append(blocks[i + 1][0])

        cfg[name] = succs

    return cfg


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <bril_json_file>")
        sys.exit(1)

    filename = sys.argv[1]

    with open(filename, "r") as f:
        bril_program = json.load(f)

    for func in bril_program.get("functions", []):
        print(f"\n=== Function: {func['name']} ===")
        instrs = func.get("instrs", [])
        blocks = form_blocks(instrs)
        cfg = get_cfg(blocks)

        entry = blocks[0][0] if blocks else None

        print("\nCFG:")
        print(json.dumps(cfg, indent=2))

        if entry:
            print("\nPath Lengths from Entry:")
            print(json.dumps(cfg_utils.get_path_lengths(cfg, entry), indent=2))

            print("\nReverse Postorder:")
            print(cfg_utils.reverse_postorder(cfg, entry))

            print("\nBack Edges:")
            print(cfg_utils.find_back_edges(cfg, entry))

            print("\nReducible?:")
            print(cfg_utils.is_reducible(cfg, entry))
