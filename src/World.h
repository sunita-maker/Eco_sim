// src/World.h
#pragma once
#include <SFML/Graphics.hpp>
#include <vector>
#include <random>

enum class TileType { Grass, Water, Rock, Fertile };
struct Tile { TileType type = TileType::Grass; float fertility = 1.f; float moisture = 1.f; };

enum class Species { Plant, Herbivore, Carnivore };

struct Entity {
    int id;
    Species species;
    sf::Vector2i pos;
    float energy;
    int age;
};

enum class Tool {
    None,
    AddWater,
    RemoveWater,
    SpawnPlant,
    SpawnHerbivore,
    SpawnCarnivore,
    ForceMigrate,
    EraseEntity
};

class World {
public:
    World(int width, int height, int tileSize);
    void update(float dt);
    void draw(sf::RenderWindow& target);
    void applyTool(Tool tool, const sf::Vector2i& gridPos);
    void reset();
    int countSpecies(Species s) const;

private:
    int m_width, m_height, m_tileSize;
    std::vector<Tile> m_tiles;
    std::vector<Entity> m_entities;
    sf::VertexArray m_tileVerts;
    std::mt19937 m_rng;
    std::uniform_real_distribution<float> m_d01;
    int m_nextId;

    // helpers
    int entityIndexAt(const sf::Vector2i& p) const;
    void rebuildVertexArray();
    sf::Color colorForTile(const Tile& t) const;
    sf::Vector2f toPixel(const sf::Vector2i& g) const;

    // behaviors
    void stepPlants(float dt);
    void stepAnimals(float dt);
};
