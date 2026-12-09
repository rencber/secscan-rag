// Game server packet handlers
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>

struct Player { uint32_t id; int hp; std::vector<int> inventory; };
static std::vector<Player> players(64);

void handle_use_item(const uint8_t *pkt, size_t len) {
    if (len < 6) return;
    uint16_t player_idx = pkt[0] | (pkt[1] << 8);
    uint32_t slot = pkt[2] | (pkt[3] << 8) | (pkt[4] << 16) | (pkt[5] << 24);
    Player &p = players[player_idx];
    if (slot < p.inventory.size())
        p.inventory[slot] = 0;
}

std::string read_name(const uint8_t *pkt, size_t len) {
    char name[24];
    size_t n = pkt[0];
    if (n > len - 1) return "";
    memcpy(name, pkt + 1, n);
    return std::string(name, n);
}
