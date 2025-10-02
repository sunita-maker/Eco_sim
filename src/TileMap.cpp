#include "TileMap.h"
#include <cstdlib>


TileMap::TileMap(int width, int height, int tileSize) : m_width(width), m_height(height), m_tileSize(tileSize) {
m_vertices.setPrimitiveType(sf::Quads);
m_vertices.resize(width * height * 4);
m_tileset.loadFromFile("assets/tiles.png");


for (int i = 0; i < width; ++i) {
for (int j = 0; j < height; ++j) {
int tileType = rand() % 3; // 0 grass, 1 water, 2 rock
int tu = tileType;
int tv = 0;


sf::Vertex* quad = &m_vertices[(i + j * width) * 4];


quad[0].position = sf::Vector2f(i * tileSize, j * tileSize);
quad[1].position = sf::Vector2f((i + 1) * tileSize, j * tileSize);
quad[2].position = sf::Vector2f((i + 1) * tileSize, (j + 1) * tileSize);
quad[3].position = sf::Vector2f(i * tileSize, (j + 1) * tileSize);


quad[0].texCoords = sf::Vector2f(tu * tileSize, tv * tileSize);
quad[1].texCoords = sf::Vector2f((tu + 1) * tileSize, tv * tileSize);
quad[2].texCoords = sf::Vector2f((tu + 1) * tileSize, (tv + 1) * tileSize);
quad[3].texCoords = sf::Vector2f(tu * tileSize, (tv + 1) * tileSize);
}
}
}


void TileMap::draw(sf::RenderTarget& target, sf::RenderStates states) const {
states.transform *= getTransform();
states.texture = &m_tileset;
target.draw(m_vertices, states);
}