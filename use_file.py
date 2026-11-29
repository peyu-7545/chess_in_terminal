from pathlib import Path
from engine import Engine, Vec, Color

data_file = Path("data.fen")

# ファイルが存在しないか空
if not data_file.exists() or data_file.stat().st_size == 0:
    data_file.write_text(Engine().to_fen(), encoding="utf-8")

engine = Engine(data_file.read_text())

uci = input()

legal = engine.get_all_legal_moves(engine.turn)

from_ = Vec.from_str(uci[0:2])
to_   = Vec.from_str(uci[2:4])

legal = [x for x in legal if x[0].from_ == from_ and x[0].to_ == to_]

if len(uci) == 5:
    promote_to = uci[4]

    if engine.turn == Color.White:
        promote_to = promote_to.upper()

    legal = [x for x in legal if x[0].action.to_ == promote_to] # type: ignore

next = engine.simulate_move(legal[0][0])

assert next

engine.update_turn(next)

data_file.write_text(engine.to_fen())