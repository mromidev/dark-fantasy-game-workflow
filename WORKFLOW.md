# The workflow, step by step

12 steps. Every step has a prompt you can paste into Claude Code. The prompts here are cleaned up versions of what I told Claude, with the lessons from the whole project already in them. Change the words in [brackets].

Go through the steps in this order. The biggest mistake is making things pretty before the game works.

---

## 1. Tell Claude the idea

Just talk. I talked for half an hour and gave it 20 pictures. Say what the player sees, what he does, who he fights and what he can choose. It doesn't have to be sorted. The template in [starter/BRIEF.md](starter/BRIEF.md) helps if you don't know where to start.

```text
I want to make a short game, about [10] minutes, in Unreal Engine.
Here is my idea: [talk as long as you want].
The pictures in the folder "reference" are only for the mood. Do not copy them and do not show them in
the game.
Do some research first: what we need, what is already on my computer, what my graphics card can do.
Then tell me your plan in a short summary. Do not build anything yet.
```

**Learned:** keep the game short. A few good minutes are better than an hour nobody wants to play.

## 2. A dashboard

There will be hundreds of pictures and files. You can't follow that in a chat.

```text
Make me a dashboard, a small website that only runs on this computer.
Tabs: Pictures, World, Assets, Story, Shots, Look, Build plan.
Every place, character, object and scene of the game gets a card with its picture and its state:
idea, waiting for my OK, approved, in the game.
Update it every time something changes, so I never have to ask what you are doing.
```

## 3. The story first

If the game is not fun as a story, good graphics don't save it.

```text
Write the story as a real script: scenes, characters, every line of dialogue.
Keep it simple enough that I can tell it in three sentences.
Give me at least two choices that change what happens next, and tell me what each one changes.
Then write the whole game as a list of steps in one file: walk, talk, choice, fight, cutscene, fail,
end.
Show me a summary. I will change it until I like it.
```

A mission is pretty much just that list. A small example is in [starter/story/flow.json](starter/story/flow.json), and `python starter/check_flow.py` walks through every possible way and tells you if a player can get stuck. In my game the whole story is in one file like this, so changing the story means changing the list.

## 4. Pictures of the world

![Approved picture of the flower meadow](img/picture-meadow.jpg)

Now make one picture for every place. I used Nano Banana inside Higgsfield, connected to Claude, so Claude writes the prompts and makes the pictures by itself. Any other picture model works too.

```text
Make one picture for every place in the story, one after the other, and show me each one.
Rules for all of them:
- it looks like a real photo from a film set, not like a painting
- one huge clean shape in every picture, and a tiny person next to it
- a dark natural frame on the left and right edge, big calm areas
- only four colours: [cobalt blue, near black, warm gold, deep red]
- the shape of my screen: [21:9]
Make the first place until I like it. Then use that picture as the style reference for all the others.
Look at every picture yourself before you show it, and redo it when something is wrong.
Do not build anything before I have approved all of them.
```

**Learned:** my first round looked fine but normal. A normal house, a normal village, a normal deer. Then I said one sentence: "everything is larger than it is." That one rule made the whole look. Find your one sentence.

The exact prompts are in [PROMPTS.md](PROMPTS.md).

## 5. Pictures of the characters

![Character sheet of the hero](img/hero-sheet.jpg)

```text
Make a character sheet for everybody in the story: full body from the front, full body from the back,
and the face up close, the same person in all three. Plain grey background, soft even light.
No scene, no strong shadows. These pictures are the plan for the 3D models.
```

**Learned:** the grey background and the flat light matter. With film light on the face, Claude can't see the real shape of it.

## 6. The whole game in grey blocks

![The meadow as grey blocks](img/grey-blocks.jpg)

Don't skip this one. Build all of it with simple shapes and play it.

```text
All pictures are approved. Now build the whole game with simple grey shapes in Unreal, in the real size,
seen through the real game camera. No textures, no details.
It has to work from the first scene to the last: walking, fights, talking, choices, cutscenes, saving.
Run Unreal hidden with scripts, no windows on my screen.
Give me one file I can double-click and play, and tell me the buttons.
```

My whole level is one road, 406 metres from the house to the castle, about 78 seconds of jogging. You don't need a big map. You need one good road with a new thing to see every few seconds.

**Learned:** when it already feels good in grey, make it pretty. When it is boring in grey, pretty won't fix it.

## 7. The real world

First Claude built the places directly in Unreal. That was slow and it looked cheap. Then I moved it to Blender, because Claude can do a lot more in there.

```text
Now make the places real, one place at a time. Build them in Blender without opening a window, then
bring them to Unreal.
Keep the ground, the road, the camera and the size of everything exactly like in the grey version.
Use real scans from Poly Haven for trees, grass, rocks, bark and ground.
Finish one place completely, put it into the game, and show me my approved picture and the game next to
each other.
Only then start the next place.
```

**For things you can't download,** like a giant helmet:

| 1. A picture of only that thing | 2. A 3D model from the picture | 3. In the game |
|---|---|---|
| ![Helmet picture](img/helmet-picture.jpg) | ![Helmet as a 3D model](img/helmet-3d.jpg) | ![Helmet in the game](img/game-forest.jpg) |

```text
Take the [giant helmet] out of the approved picture: make a new picture of only this object,
on a plain light grey background, flat light, nothing cut off.
Then turn that picture into a 3D model with PBR textures.
Check the model from 8 sides before you use it. Look at the scale: put a 1.8 m person next to it.
```

I used Tripo H3.1 inside Higgsfield for this, but any tool that turns a picture into a 3D model works. The settings are in [PROMPTS.md](PROMPTS.md).

**Learned:**

- Don't make trees and grass this way. Leaves come out as solid lumps.
- Don't start a new map when you only want it to look better. We almost did. Then I said: "make the old one more realistic."
- Give everything the same wind: grass, trees, flowers, capes. It makes the world feel alive.

## 8. The real characters

| The picture and the head | The finished hero |
|---|---|
| ![Face picture next to the 3D head](img/face-fit.jpg) | ![The finished hero](img/hero-finished.jpg) |

I never opened Unreal for this. Claude does it with scripts. Only the Epic login is yours.

```text
Make the hero as a MetaHuman from his approved character sheet, hidden, with scripts.
Work in this order and show me a picture after each step:
1. The face only, in plain grey, no skin and no hair. Lay it over my picture and fix it until the shape
fits.
2. The hair and the beard.
3. The skin: a colour picture and a normal map, with scars and wrinkles in both.
4. The clothes: every metal plate follows only one bone, so it stays hard. Leather and cloth bend with
the body.
5. Hide the skin under the clothes, so nothing pokes through.
6. A little spring and some wind on the cape and the scarf.
Then test him standing, running, swinging a sword and falling.
When he is right, do the same for everybody else.
```

**Learned:**

- If he doesn't look like your guy in grey, the skin won't save it.
- Make armour in pieces: shoulder, chest, arm, boot. One piece, one picture, one model. Each metal plate then hangs on one bone, like the shoulder in this picture:

  ![The shoulder plate follows one bone](img/one-bone.jpg)

- Children are the hardest. Mine looked like small adults first.
- Judge skin colour in plain white light. Mine looked orange, and it was only my lamp.

## 9. Light and dirt

| Without the light | With the light |
|---|---|
| ![The place without its light](img/light-off.jpg) | ![The same place with its light](img/game-forest.jpg) |

This took so much time, and it makes a huge difference.

```text
Give every place its own light: its own sun, fog and brightness. [Meadow: bright sun. Monster: only the
moon. Castle: red glow.]
Put the sun behind the trees where you want light rays.
Nothing is clean: mud on the road, moss on the rocks, scratches on the armour.

Then work in a loop, one place at a time:
change one thing, take a picture through the game camera, put it next to my approved picture,
write down the three biggest differences, fix the biggest one, and start again.
Stop when you can't find a difference that a player would see. Keep the old version when the new one is
not better.
```

**The list for things that look cheap.** Let Claude check every place against it:

1. The light Unreal gives you by default, with automatic brightness
2. Everything is middle grey. Make the picture tiny and black and white. Can you still see the road and the big shape?
3. Wrong size. Put a person next to it.
4. Grass and rocks spread evenly like noise. Nature grows in groups.
5. Things that float or cut into the ground with a hard edge
6. Fog, glow and blur that hide weak models. Turn them off and look again.
7. Nothing moves. Stand still for 5 seconds. At least four things should move in the wind.

## 10. The moves

![A fight in the game](img/fight.jpg)

You type a move into Kimodo and it makes the animation. It runs on your own computer.

```text
Make a list of every move the game needs: attacks, blocks, dodges, getting hit, dying, for every kind of
fighter.
Every soldier fights in his own way: [sword, axe, spear and shield].
Write one plain sentence per move for Kimodo: one person, one action, how long it takes.
Make several takes of each, throw away the bad ones, and put the best into the game.
Then film every fight in the game from the side and from the player's camera.
```

Then hand the films to a second model. I used Astra, because it's really good at this.

```text
Go through this fight film picture by picture.
Write down everything that looks wrong: the picture number, what is wrong, how bad it is from 1 to 5,
and how to fix it.
Look for sliding feet, blades that miss, hits without weight, bodies that go through each other,
and moments where the camera can't see the hit.
Then fix the list, worst first, and film the fight again.
```

**Learned:** make a lot more than you need. I made more than 300 moves. And it still looks a little stiff, that is the honest answer without a motion capture studio.

## 11. Voices, music and sounds

```text
Voices: find a voice for every character. Let each voice say the same two lines, and pick the best by
ear.
Then make every line of the script. Check that every word is right.
Listen to all of them again. If one sounds flat, make it again.

Music: only where it helps. No music while somebody asks you an important question.

Sounds: make the swords, footsteps, armour and wind from free recordings (CC0 only), several versions of
each,
and write down where every file comes from.

In the game: when somebody talks, the music and the wind go down. Never two voices at the same time.
```

My voices and the music come from Higgsfield. I used ready voices, nobody was cloned. Any other voice tool works the same way, or record your friends. Most sounds are built by Astra from free recordings.

**Learned:** a second model with ears is worth it. Astra found seven lines that sounded flat, and Claude made them again.

## 12. Testing

```text
Build a robot that plays the game by itself, without the graphics card if possible.
It plays from the first scene to the last. It takes every choice and the wrong road on purpose.
It runs and pushes into every wall, rock and tree along the way, and it writes down where it gets stuck
or falls.
Fix every place it finds, then let it play again.
After every big change it has to finish the whole game before you give me a new version.
Always keep the last version that worked.
```

My robot pushed against about 70,000 spots and tested 159 ways through the story.

**Learned:** the robot does not replace you. It said everything is fine, then I played it and got stuck at the village gate because I didn't know what to do. Play it yourself, with a controller, and tell Claude every moment that annoyed you.

---

## Let it work while you sleep

This is how one person gets this done. When the pictures are approved, Claude doesn't need you for hours.

```text
I am going to sleep. Do not ask me anything, decide by yourself and stay close to the approved pictures.
Use several agents at the same time: world, plants, characters, clothes and creatures, fights, story,
sound, walking and testing.
Every agent only changes its own folder. Only one job uses the graphics card at a time.
Save after every step and write into the notes what works and what doesn't.
When you are done, I want one file to double-click, 10 pictures, and a list of what is still bad.
```

Copy [starter/CLAUDE.md](starter/CLAUDE.md) into your project first. These are the rules that stop the agents from breaking each other's work.
