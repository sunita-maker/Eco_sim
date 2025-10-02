#pragma once
#include <SFML/Graphics.hpp>


class TileMap : public sf::Drawable, public sf::Transformable {
public:
TileMap(int width, int height, int tileSize);
void draw(sf::RenderTarget& target, sf::RenderStates states) const override;


private:
sf::VertexArray m_vertices;
sf::Texture m_tileset;
int m_width, m_height, m_tileSize;
};