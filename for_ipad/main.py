from pathlib import Path
import sys

parent_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(parent_dir))

from engine import Engine, Vec, Color

Path("data.fen").touch(exist_ok=True)

with (
    open("input.txt", "r", encoding="utf-8") as input,
    open("data.fen", "r", encoding="utf-8") as data,
):
    uci_move = input.read().strip()
    game_data = data.read().strip()

    if game_data != "":
        engine = Engine(game_data)
    else:
        engine = Engine()

    legal = engine.get_all_legal_moves(engine.turn)

    print([f"{x[0].from_}{x[0].to_}" for x in legal])

    from_ = Vec.from_str(uci_move[0:2])
    to_   = Vec.from_str(uci_move[2:4])

    legal = [x for x in legal if x[0].from_ == from_ and x[0].to_ == to_]

    if len(uci_move) == 5:
        promote_to = uci_move[4]

        if engine.turn == Color.White:
            promote_to = promote_to.upper()

        legal = [x for x in legal if x[0].action.to_ == promote_to] # type: ignore

    next = engine.simulate_move(legal[0][0])

    assert next

    engine.update_turn(next)

with open("data.fen", mode="w", encoding="utf-8") as f:
    print(engine.to_fen())
    f.write(engine.to_fen())