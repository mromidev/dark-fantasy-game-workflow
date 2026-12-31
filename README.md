# Dark Fantasy Game Workflow

![The forest gate in the finished game](img/forest-gate.jpg)

This is the full workflow behind my dark fantasy game, made with **Claude Opus 5.6** in Unreal Engine 5.8. It has a story, cutscenes, choices, three kinds of soldiers, a boss fight and a duel. It is part one of a story and takes about 10 minutes to play.

All 12 steps are in here, with the prompts. It is free, take what you need.

> Higgsfield sponsored the video this page belongs to. I used it for the pictures, a lot of the 3D models, the voices and the music. You can use other tools for that, the steps stay the same.

## Start here

Open Claude Code in an empty folder and paste this:

```text
Read https://github.com/mromidev/dark-fantasy-game-workflow, all of it, starting with WORKFLOW.md.
I want to make my own game with this workflow.
First check what is already installed on my computer and what my graphics card can do.
Tell me what is missing, how big each download is, and ask me before you install anything.
Copy starter/CLAUDE.md into this folder, so you keep the rules.
Then ask me for my idea and my reference pictures, and start with step 1.
```

## What is in here

| File | What it is |
|---|---|
| [WORKFLOW.md](WORKFLOW.md) | The 12 steps, each with a prompt you can paste and the mistakes I made |
| [PROMPTS.md](PROMPTS.md) | The exact prompts behind the pictures, the 3D models, the moves and the sounds |
| [TOOLS.md](TOOLS.md) | The short tool list for Claude |
| [starter/](starter) | A rules file for Claude, a template for your first message, and a small mission list with a checker |
| [CREDITS.md](CREDITS.md) | Everybody whose work is in the game or the video |

## From the picture to the game

First I approve a picture. Then the game has to look like the picture.

| The picture | The game |
|---|---|
| ![Picture of the forest gate](img/picture-forest.jpg) | ![The forest gate in the game](img/game-forest.jpg) |
| ![Picture of the giant stag](img/picture-stag.jpg) | ![The giant stag in the game](img/game-stag.jpg) |
| ![Picture of the castle](img/picture-castle.jpg) | ![The castle in the game](img/game-castle.jpg) |

## The order

1. **The idea.** Talk for as long as you want and add pictures of worlds you like.
2. **A dashboard.** One page on your computer where you see every place, character and scene.
3. **The story.** Script, characters, dialogue and choices, before anything looks good.
4. **Pictures of the world.** You approve them one by one.
5. **Pictures of the characters.** Front, back and face, on plain grey.
6. **Grey blocks.** The whole game, playable, and ugly.
7. **The real world.** Built in Blender, then moved to Unreal.
8. **The real characters.** MetaHuman, then hair, skin, clothes and cloth physics.
9. **Light and dirt.** This one takes a lot of time.
10. **The moves.** Kimodo makes them, Astra checks them picture by picture.
11. **Voices, music and sounds.**
12. **Testing.** A robot that plays your game and runs into every wall.

## The tools

| Tool | What I used it for | Price |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) with Opus 5.6 | Plans, writes all the code, runs Blender and Unreal | Paid plan |
| [Unreal Engine](https://www.unrealengine.com) 5.8 | The game itself | Free to start, see Epic's licence |
| [MetaHuman](https://www.metahuman.com) | All the people | Free to start, see Epic's licence |
| [Blender](https://www.blender.org) | Building the places before they go into Unreal | Free |
| [Higgsfield](https://higgsfield.ai/mcp) | Reference pictures, 3D models, voices, music | Paid, works with credits |
| [Poly Haven](https://polyhaven.com) | Trees, grass, rocks, ground | Free, CC0 |
| [Megascans on Fab](https://www.fab.com) | Moss and forest ground | Free, see the licence on each page |
| [Kimodo](https://github.com/nv-tlabs/kimodo) | You type a move, it makes the animation | Free, open source |
| [ChatGPT](https://chatgpt.com) (Astra agents) | Checks the fights and the voices, makes the sounds | Paid plan |

## What your computer needs

- I built and tested the game on one NVIDIA RTX 5070 with 12 GB. The game runs at about 60 frames a second on an ultrawide monitor, with Unreal's upscaling on.
- Building one MetaHuman took up to 16 GB of memory, with nothing else heavy running.
- Kimodo wants about 17 GB of graphics memory. With a smaller card, set `TEXT_ENCODER_DEVICE=cpu`.
- Test pictures and builds fill your drive fast. Mine once lost 16 GB in about an hour, so let Claude clean up its own old tests.

## Real numbers

- First version you can play: about 6 hours after my first message. It was grey and ugly.
- Last version: number 14, about 44 hours after my first message. Claude also worked while I was sleeping.
- About 1,345 Higgsfield credits. That is the pictures, 47 3D models, the voices and the music.
- More than 300 moves from Kimodo. You make many and keep the good ones.
- It was not one prompt. I wrote about 50 messages.

## Not in here

- **The game and its files.** The people are MetaHumans, and some of the ground is from Megascans. I can't pass those on.
- **My 20 reference pictures.** They are by other artists. Use pictures you like for your own world.

## License

The text and the files in `starter` are [MIT](LICENSE). Every tool and every model keeps its own licence. The pictures show my own game.
