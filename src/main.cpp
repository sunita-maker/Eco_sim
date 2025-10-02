// src/main.cpp
#include <SFML/Graphics.hpp>
#include "World.h"
#include <string>

int main() {
    const int GRID_W = 100, GRID_H = 100, TILE_SIZE = 8;
    sf::RenderWindow window(sf::VideoMode(GRID_W * TILE_SIZE, GRID_H * TILE_SIZE + 40), "EcoSim - Interactive");
    window.setFramerateLimit(60);

    World world(GRID_W, GRID_H, TILE_SIZE);

    bool paused = false;
    float simAccumulator = 0.f;
    const float SIM_TICK = 0.25f;
    sf::Clock clock;

    // simple UI state
    Tool selectedTool = Tool::None;

    // Load font for UI text (optional - put a font in assets/font.ttf)
    sf::Font font;
    font.loadFromFile("assets/font.ttf"); // ignore failure; text won't show if missing

    // Toolbar layout (simple)
    struct ToolButton { Tool tool; std::string label; sf::FloatRect rect; };
    std::vector<ToolButton> buttons = {
        {Tool::AddWater, "Add Water", {5, (float)GRID_H*TILE_SIZE + 5, 110, 30}},
        {Tool::RemoveWater, "Remove Water", {120, (float)GRID_H*TILE_SIZE + 5, 130, 30}},
        {Tool::SpawnPlant, "Spawn Plant", {260, (float)GRID_H*TILE_SIZE + 5, 110, 30}},
        {Tool::SpawnHerbivore, "Spawn Herb", {375, (float)GRID_H*TILE_SIZE + 5, 110, 30}},
        {Tool::SpawnCarnivore, "Spawn Carn", {490, (float)GRID_H*TILE_SIZE + 5, 110, 30}},
        {Tool::ForceMigrate, "Force Mig", {605, (float)GRID_H*TILE_SIZE + 5, 110, 30}},
        {Tool::EraseEntity, "Erase", {720, (float)GRID_H*TILE_SIZE + 5, 80, 30}},
    };

    while (window.isOpen()) {
        sf::Event ev;
        while (window.pollEvent(ev)) {
            if (ev.type == sf::Event::Closed) window.close();
            if (ev.type == sf::Event::KeyPressed) {
                if (ev.key.code == sf::Keyboard::Space) paused = !paused;
                if (ev.key.code == sf::Keyboard::R) world.reset();
            }
            if (ev.type == sf::Event::MouseButtonPressed) {
                sf::Vector2f mpf = (sf::Vector2f)sf::Mouse::getPosition(window);
                // click toolbar?
                for (auto &b : buttons) {
                    if (b.rect.contains(mpf)) {
                        selectedTool = b.tool;
                        goto handled; // break out
                    }
                }
                // else apply the selected tool to grid tile / entity
                if (mpf.y < GRID_H * TILE_SIZE) {
                    int gx = (int)mpf.x / TILE_SIZE;
                    int gy = (int)mpf.y / TILE_SIZE;
                    world.applyTool(selectedTool, {gx, gy});
                }
            }
            handled: ;
        }

        float dt = clock.restart().asSeconds();
        if (!paused) simAccumulator += dt;
        while (!paused && simAccumulator >= SIM_TICK) {
            world.update(SIM_TICK);
            simAccumulator -= SIM_TICK;
        }

        window.clear(sf::Color(10, 10, 40));
        world.draw(window);

        // draw toolbar
        for (auto &b : buttons) {
            sf::RectangleShape r;
            r.setPosition({b.rect.left, b.rect.top});
            r.setSize({b.rect.width, b.rect.height});
            r.setFillColor((b.tool == selectedTool) ? sf::Color(100, 180, 220) : sf::Color(80, 80, 80));
            r.setOutlineColor(sf::Color::White);
            r.setOutlineThickness(1.f);
            window.draw(r);
            if (font.getInfo().family != "") {
                sf::Text t(b.label, font, 14);
                t.setPosition(b.rect.left + 6, b.rect.top + 6);
                t.setFillColor(sf::Color::Black);
                window.draw(t);
            }
        }

        // HUD text
        if (font.getInfo().family != "") {
            std::string s = "Plants: " + std::to_string(world.countSpecies(Species::Plant))
                + "  Herbivores: " + std::to_string(world.countSpecies(Species::Herbivore))
                + "  Carnivores: " + std::to_string(world.countSpecies(Species::Carnivore))
                + "   (Space pause, R reset)";
            sf::Text info(s, font, 14);
            info.setPosition(5, (float)GRID_H*TILE_SIZE - 20);
            info.setFillColor(sf::Color::White);
            window.draw(info);
        }

        window.display();
    }

    return 0;
}
