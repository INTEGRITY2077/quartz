import sys
sys.path.insert(0, "/mnt/d/0_PROJECT/openarms/src")
from core.board.ring_card import RingCard, Ring, render_ring_card

card = RingCard(
    node_id="node-5cc306282c5248c5950e028b0d77fa31",
    title="HexoMap 시각화 엔진 · 참조 방식",
    taxon="enrichment",
    lane="검증",
    current_decision=(
        "hexpack 육각타일(Pencil \"실측·렌즈2 core\")을 우리 데이터로 재현, 로컬 Quartz가 서빙.\n"
        "참조=node_id/slug 심볼릭 바인딩; OPENARMS_WIKI_BASE_URL 설정 시 클릭 URL로 승격."
    ),
    current_basis="reference-is-spec (레퍼런스는 재현하는 것)",
    wiki_slug="hexomap-viz-engine",
    first_ts="07-08 01:52",
    current_ts="07-08 08:57",
    rings=[
        Ring(1, "aizax 공개 Cloudflare Pages 배포", "접수", "로컬 도메인으로 가볍게 먼저 요구"),
        Ring(2, "경량 로컬 Quartz로 전환", "진행", "공개 배포 무거움 → 로컬 우선"),
        Ring(3, "Quartz 기본 포스그래프로 커뮤니티 시각화", "진행", "시각화 방식 미결 → 그래프 필요"),
        Ring(4, "Quartz 제너릭 그래프 채택", "검증", "유저 요구=Pencil 육각, 제너릭=상상 대체물(위반)"),
    ],
)
print(render_ring_card(card))
print("\n--- 리밸런싱 시뮬레이션: 6번째 결정 도착 → edit-in-place ---")
# 새 결정이 현재를 대체 = 현재를 링으로 밀고, 새 현재 세팅 (같은 node_id, 같은 메시지 edit)
card.rings.append(Ring(5, card.current_decision.splitlines()[0], card.lane, "참조 클릭 불가 지적 → 바인딩 재설계"))
card.current_decision = "참조는 헥소노드 node_id 단일 바인딩. 카드·위키·지도가 같은 node_id 조회."
card.current_basis = "kanban-node = canonical decision node (1 id → 3 표면)"
card.lane = "완료"
card.current_ts = "07-08 09:05"
print(render_ring_card(card))
