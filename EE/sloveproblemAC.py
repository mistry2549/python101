import matplotlib.pyplot as plt
import networkx as nx

# สร้างกราฟแทนวงจรหลังปิดแหล่งจ่าย
G = nx.Graph()

# โหนด
nodes = ["RL_terminal", "Node_C", "Ground", "Open_Left"]
G.add_nodes_from(nodes)

# สายไฟ
# แหล่งแรงดัน 25V ถูก short ทำให้ Node_C และ Ground เป็น node เดียวกัน (จะแสดงเส้นสั้น)
# 20Ω ถูก bypass จึงไม่วาด
# 4Ω ยังอยู่ระหว่าง RL_terminal และ Ground
G.add_edge("RL_terminal", "Ground", label="4Ω")

# Open circuit ทางซ้ายเพราะปิดแหล่งกระแส 3A
# ไม่ต่ออะไรจาก Node_C ไปซ้าย

# วาดวงจร
pos = {
    "RL_terminal": (2, 0),
    "Ground": (0, 0),
    "Node_C": (0, 0),  # Node_C และ Ground คือจุดเดียวกัน
    "Open_Left": (-2, 0)
}

plt.figure(figsize=(5, 3))
nx.draw(G, pos, with_labels=True, node_color="lightyellow", node_size=1500, font_size=10)
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, "label"), font_size=10)

plt.title("วงจรหลังปิดแหล่งจ่าย (Norton/Thevenin R_eq)")
plt.axis("off")
plt.show()



