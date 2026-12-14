# Find your way around PSense SCD

**PSense Academy · Tour 1 of 2** · The screen of PSense SCD, and where everything is

_Applies to PSense SCD 1.2.90 · Goes with the Tour 1 video (4:44)_

Video: Tour 1 · Find your way around PSense SCD (4:44) (YouTube link added after upload). The same guide as a file: [PDF](psense-academy-tour-1-find-your-way-around.pdf) · [Word](psense-academy-tour-1-find-your-way-around.docx).

This guide covers the same ground as the Tour 1 video. Read it beside the app, or keep it as a reference after watching. By the end, you'll know what every part of the screen is for.

**Before you start:** open PSense SCD. If you have never opened a project, your screen looks like the picture below.

## 1. The five areas

![The first screen of PSense SCD, with its five areas numbered.](images/fig01.png)

_The first screen of PSense SCD, with its five areas numbered._

1. **Top bar.** The menus on the left and the main buttons on the right.
2. **Rail.** A narrow strip that opens your projects, the nodes and more.
3. **Assistant.** Ask in plain words, or describe a flow you want.
4. **Work area.** Where you plan, build, run and inspect a flow.
5. **Status bar.** Where you are, and what is open.

This layout is called the **AI-first workspace**. It's what PSense SCD shows when it opens.

## 2. The top bar

Start at the top right, with the buttons you'll press most.

![The buttons at the top right.](images/fig02.png)

_The buttons at the top right._

|  | Button | What it does | Shortcut |
|---|---|---|---|
| 1 | Validate (shield) | Checks the flow and finds mistakes before you run it. | ⌘⇧V |
| 2 | Active flow | Shows which flow Run will start. |  |
| 3 | Run (play) | Runs the flow. | F5 |
| 4 | Save (disk) | Saves your changes. | ⌘S |
| 5 | AI | Shows or hides the assistant. |  |

On the left of the top bar are the menus:

- **File** opens a folder, creates a new project and opens Settings.
- **Run** has Run Flow (F5), Stop Flow (Shift+F5) and Validate Flow (⌘⇧V). They stay grey until a flow is open.
- **Tools** opens the bigger workspaces, such as Workflow for people's tasks and approvals, the Query Workbench for databases, and Cortex Studio. Later academy lessons cover each of them.
- **View** changes what you see: one pane at a time with ⌘1 to ⌘6, how wide the work area is, the mini map, a light theme and the classic layout.
- **Help** is covered at the end of this guide.

![The Run menu, grey because no flow is open yet.](images/fig03.png)

_The Run menu, grey because no flow is open yet._

## 3. The rail

The rail is the narrow strip on the far left. Each icon opens a panel beside it.

### Projects

![Projects, for a new user with no projects yet.](images/fig04.png)

_Projects, for a new user with no projects yet._

**Projects (1)** is where your projects live. A new user has none yet, so it offers two ways to start: **Create a project (2)**, or **Start from a Template (3)**, which gives you a project that already works. Tour 2 starts from a template.

### Nodes

![The node palette.](images/fig05.png)

_The node palette._

Nodes is the panel you'll open most. Every step in a flow is a **node**: something that receives data, changes it, stores it or sends it on.

- The palette sorts nodes into **categories (2)**, such as Core, Database and Protocols. Pick a category to see its nodes.
- Or **search (1)** by name.
- The **heart (3)** keeps your favourites.

### Search, DevOps and History

- **Search** finds text in your open project.
- **DevOps** helps with apps you have deployed.
- **History** keeps every conversation with the assistant, here on this computer.

**Classic** and **Settings** sit at the foot of the rail. Both are covered later in this guide.

## 4. The assistant

Beside the rail is the assistant. Type a question, or describe a flow you want. The chips under the message box change how it works.

![The assistant's chips, with the mode list open.](images/fig06.png)

_The assistant's chips, with the mode list open._

|  | Chip | What it does |
|---|---|---|
| 1 | Mode | **Chat** to ask and explain, **Build** to plan and generate a new flow, and **Edit** to change the flow you have open. |
| 2 | BRD | Attaches a requirements document. |
| 3 | Model | Picks the AI model. Local models run on this computer; cloud models need a key. |

## 5. The work area

The middle of the screen is the work area. It has six tabs; ⌘1 to ⌘6 open them.

![The six tabs of the work area.](images/fig07.png)

_The six tabs of the work area._

| Tab | Shortcut | What it shows |
|---|---|---|
| Plan | ⌘1 | The steps the assistant proposes. |
| Flow | ⌘2 | The canvas, where you see and connect the nodes. |
| App | ⌘3 | Previews of screens built on your flows. |
| Run | ⌘4 | The logs and problems. |
| Files | ⌘5 | Your project's files. |
| Data | ⌘6 | Questions to your databases, read-only. |

![Half, three quarters, full, or fold.](images/fig08.png)

_Half, three quarters, full, or fold._

On the right of the tabs, choose how wide the work area is: **half**, **three quarters** or **full**. Or **fold** it away (⌘\).

## 6. The status bar

The status bar along the bottom tells you where you are.

![The left half of the status bar.](images/fig09.png)

_The left half of the status bar._

1. The **workspace**.
2. The **organisation** (here: demo / people / HR).
3. **Who you're working as.** Here that's Guest as Requester, because nobody has signed in.
4. The number of **nodes** in the open flow.
5. The number of **connections** between them.

On the right of the status bar, **run** opens the logs (⌘J) and **dark** switches the theme.

## 7. Settings

![Settings.](images/fig10.png)

_Settings._

**Settings**, at the foot of the rail, holds:

1. The **AI models** the assistant can use.
2. Your **connections** to other systems.
3. The **theme**.
4. **Explain my setup**, which shows how PSense is set up on this computer.

## 8. The classic layout

Prefer a classic editor layout? Click **Classic** at the foot of the rail. You get a welcome page with **Start (1)**, **Recent (2)** and **Learn (3)**, and the **explorer (4)** on the left.

![The classic layout: the welcome page and the explorer.](images/fig11.png)

_The classic layout: the welcome page and the explorer._

To come back, choose **View ▸ Use the AI-first workspace**.

## 9. When you're lost

- Press **⌘K** to search every action in the command palette.
- Press **?** to see all the keyboard shortcuts.
- The **Help** menu opens the node documentation and the user guides.

![The command palette (⌘K).](images/fig12.png)

_The command palette (⌘K)._

## Keyboard shortcuts worth learning

| Keys | What they do |
|---|---|
| ? | Show all keyboard shortcuts |
| ⌘K | Open the command palette |
| ⌘1 … ⌘6 | Open the Plan, Flow, App, Run, Files or Data pane |
| ⌘J | Show or hide the Run pane |
| ⌘\ | Fold or unfold the work area |
| ⌘I | Go to the assistant's message box |
| ⌘P | Switch between flows |
| ⌘S | Save the flow |
| ⌘⇧V | Validate the flow |
| F5 | Run the flow |
| ⇧F5 | Stop the flow |

## Recap

- **Buttons** at the top.
- **Projects and nodes** on the rail.
- The **assistant** beside them.
- Your **work** in the middle.
- The **status** at the bottom.

> **Next: Tour 2, The everyday buttons.** You'll open a project from a template, run its flow, watch what it does and stop it.
