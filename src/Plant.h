#pragma once
#include "Entity.h"


class Plant : public Entity {
public:
Plant(int x, int y);
void update() override;
void draw(sf::RenderWindow& window) override;
private:
sf::CircleShape shape;
};