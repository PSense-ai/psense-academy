# The everyday buttons

**PSense Academy · Tour 2 of 2** · Open a project, run a flow, and stop it

_Applies to PSense SCD 1.2.90 · Goes with the Tour 2 video (3:40)_

Video: Tour 2 · The everyday buttons (3:40) (YouTube link added after upload). The same guide as a file: [PDF](psense-academy-tour-2-the-everyday-buttons.pdf) · [Word](psense-academy-tour-2-the-everyday-buttons.docx).

This guide covers the same ground as the Tour 2 video. You'll create a project from a template, read its flow, look at a node's settings, validate and save, run the flow, watch what it does, and stop it.

**Before you start:** take Tour 1 first, so you know the five areas of the screen. Nothing needs to be installed or signed in: the template used here runs on your own computer.

## 1. Start from a template

1. Click **Projects** on the rail. A new user has no projects yet, so the panel offers **Create a project** and **Start from a Template**.
2. Click **Start from a Template**. There are more than five hundred templates.
3. **Search** them, or **filter** them by family. Each card says what it needs, for example "You need: PostgreSQL".
4. Find **Scheduled job (every 5 minutes)**. It runs on this machine with nothing else to set up.
5. Click **Use template**, type a project name (here **my-first-project**), and click **Create project**.

![The template gallery: search (1), the family filter (2), what a template needs (3), and the Scheduled job card (4).](images/fig01.png)

_The template gallery: search (1), the family filter (2), what a template needs (3), and the Scheduled job card (4)._

![Name the project (1), then Create project (2).](images/fig02.png)

_Name the project (1), then Create project (2)._

PSense creates the project, records it in the project's history, and opens its flow. A message confirms it: “Press Run to start it.”

## 2. Read the flow

A flow reads from left to right. Each circle is a **node**; the lines between them are the **connections**.

![The flow every_five_minutes, from the Scheduled job template.](images/fig03.png)

_The flow every_five_minutes, from the Scheduled job template._

|  | Node | What it does |
|---|---|---|
| 1 | start_marker | Where the flow begins. |
| 2 | every_five_minutes_tick | A **scheduler**. It fires every five minutes. |
| 3 | heartbeat_record | A **transformer**. It builds a heartbeat record. |
| 4 | write_heartbeat | A **file writer**. It saves the record as a file. |
| 5 | end_marker | Where the flow ends. |

To move around the canvas, use the buttons in its corner: **zoom in**, **zoom out** and **fit the whole flow** on the screen. The **mini map** shows where you are, and the status bar counts the nodes and connections (here 5 and 4).

## 3. A node's settings

Click a node to open its settings, in the **Config** tab below the canvas.

![The scheduler's settings.](images/fig04.png)

_The scheduler's settings._

1. The node's **name**.
2. The **Wizard** guides you step by step...
3. ...or **Expert (JSON)** shows every setting at once.
4. The wizard's steps for a scheduler: Schedule, Interval, Trigger, Retry and Review.

**Docs**, at the right of the name, opens the node's documentation.

![Expert (JSON): every five minutes (1), starting immediately.](images/fig05.png)

_Expert (JSON): every five minutes (1), starting immediately._

Here the scheduler runs every **5 minutes**, and **start_immediately** is true, so it also fires once as soon as the flow starts.

## 4. Validate, save, and look back

Before you run, check and keep your work with the buttons at the top right.

![History, Validate, Run and Save.](images/fig06.png)

_History, Validate, Run and Save._

|  | Button | What it does | Shortcut |
|---|---|---|---|
| 1 | Project history | Shows every save as a checkpoint you can look back on. |  |
| 2 | Validate (shield) | Checks the flow. Here: “Flow validation passed”, no problems detected. | ⌘⇧V |
| 3 | Run (play) | Starts the flow. | F5 |
| 4 | Save (disk) | Saves the flow. Here: “Flow saved successfully!” | ⌘S |

![Project history: the save, and the project's creation from the template.](images/fig07.png)

_Project history: the save, and the project's creation from the template._

## 5. Run the flow

Press **Run** (or F5). The **Run** window lets you choose which flows to start.

![The Run window.](images/fig08.png)

_The Run window._

1. **Flows to run.** Tick the ones you want...
2. ...or tick none: then the runtime loads every flow in the project.
3. **Launch** starts them.

## 6. Watch it run

While the flow runs, the status bar says **running**, and the Run button becomes a **Stop** button. Below the canvas, the Run pane shows what's happening. The search box and **Export** sit at the right of the Server Logs tab.

![Server Logs: filter by level (1). A search for trigger finds the scheduler firing (2).](images/fig09.png)

_Server Logs: filter by level (1). A search for trigger finds the scheduler firing (2)._

| Tab | What it shows |
|---|---|
| Server Logs | The log as it happens. Filter it by level, search it, export it. |
| Debug | Every step as it starts and finishes (ENTER and EXIT for each node). |
| Monitor | Whether the flow is healthy, with its messages and errors. Here: healthy, 1 message, 0 errors. |
| Problems | Anything to fix. Here: no problems detected. |
| Servers | The services on this computer, and which ones are running. |

![Debug: each node as it starts (ENTER) and finishes (EXIT).](images/fig10.png)

_Debug: each node as it starts (ENTER) and finishes (EXIT)._

## 7. The result

A project is an ordinary folder. **src** holds the flows, and **data** holds what they write.

![The project folder (1, 2), the heartbeat file (3), and what it holds (4).](images/fig11.png)

_The project folder (1, 2), the heartbeat file (3), and what it holds (4)._

The flow wrote a **heartbeat file** in data/heartbeat, with the time and what triggered it. While the flow runs, a new file arrives every five minutes.

## 8. Stop the flow

Press **Stop** (or Shift+F5, or Run ▸ Stop Flow). The log shows the flow shutting down, the status bar no longer says running, and the Stop button turns back into **Run**.

![The log as the flow stops.](images/fig12.png)

_The log as the flow stops._

## The everyday loop

1. Start from a **template**.
2. **Read** the flow.
3. **Check** a node's settings.
4. **Validate** (⌘⇧V).
5. **Save** (⌘S).
6. **Run** (F5).
7. **Watch** the Run pane.
8. **Stop** (⇧F5).

> **Next: your first flow.** In the Foundation course, you'll build a flow yourself, step by step.
