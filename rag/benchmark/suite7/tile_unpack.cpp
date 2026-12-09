#include <cstdint>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

namespace fs = std::filesystem;

std::vector<uint8_t> alloc_tile(uint32_t width, uint32_t height) {
    if (width == 0 || height == 0 || width > 16384 || height > 16384)
        throw std::invalid_argument("bad dimensions");
    size_t total = static_cast<size_t>(width) * height;
    if (total > std::numeric_limits<size_t>::max() / 4)
        throw std::overflow_error("too large");
    return std::vector<uint8_t>(total * 4);
}

fs::path safe_target(const fs::path& dest, const std::string& entry) {
    fs::path base = fs::weakly_canonical(dest);
    fs::path target = fs::weakly_canonical(base / entry);
    auto rel = target.lexically_relative(base);
    if (rel.empty() || *rel.begin() == "..")
        throw std::runtime_error("entry escapes destination");
    return target;
}

void write_entry(const fs::path& dest, const std::string& name, const std::vector<uint8_t>& data) {
    fs::path out = safe_target(dest, name);
    fs::create_directories(out.parent_path());
    std::ofstream f(out, std::ios::binary);
    f.write(reinterpret_cast<const char*>(data.data()), static_cast<std::streamsize>(data.size()));
}
