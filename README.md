
Through two features of a fictional POS system, the main goal of this exercise is to explore:

- Navigation using symbol keys and numeric keys to move through the interface without using the __Enter__ key.

- Inputs through text and symbol keys (+ / -) to increase or decrease quantities.
  
- Outputs such as visual alerts and text messages.

At the moment, only the final CLI (Command-Line Interface) version is available. A graphical version is currently under development, and several drafts already exist.

### Feature A – Draft for a Monitoring Feature (Any Input, Any Output)

#### UX Proposal:

##### _Input_
Use the __+__ and __-__ keys to increase or decrease quantities.
##### _Navigation_
The following symbol keys are used:

******* : Acts as a pointer or selector.
**/** : Exit the program or leave the threshold configuration screen.
**.** : Reset the values on the main screen.
##### _Output_
The system displays visual alerts using different colors to represent different threshold levels.

The image below are examples, still in testing phase, not the final display.

<img width="1013" height="306" alt="draft" src="https://github.com/user-attachments/assets/2bf2437a-47c3-48ec-a86b-749ddddfe24b" />



#### Possible Applications

##### Cold Storage Monitoring
**Input**: Sensor readings and configurable thresholds or business rules.

**Output**: The system sends a response, such as a SMS, email, or activates a physical mechanism. This response may be a single alert or the first in a sequence of alerts based on predefined minimum and maximum thresholds.

#### Irrigation System
**Input**: Moisture sensors or thermometers monitoring different greenhouse zones within predefined limits.

**Output**: Automatically activates the irrigation system for a specified amount of time.

#### Inventory Replenishment
**Input**: When an item's inventory reaches a predefined minimum level.

**Output**:: The system automatically sends a replenishment request to the warehouse or distribution center (DC), ensuring optimal inventory levels and automating the restocking process.

---

### Feature B – Using Text as SKUs

#### UX Proposal

##### Input
In this version, two keywords are used as SKUs to simulate both product entry and product sales.

##### Navigation
From the main menu, users select options using the numeric keys **1**, **2**, and **3**, and the combined use of the  _*/_ keys serves as the exit mechanism.

##### Output
Status messages
Confirmation and notification messages

The image below are examples, still in testing phase, not the final display.
<img width="788" height="261" alt="image" src="https://github.com/user-attachments/assets/81a27916-3b57-4251-9cea-8fa617622510" />

#### Possible Applications

##### Education
 - Filling in blanks with word-based answers during exams, particularly for spelling practice or foreign language learning.
 - Interactive lessons and gamified training, where entering a specific keyword unlocks the next lesson or level.
##### Interactive Fiction and Video Games
In an interactive story, for example, a magic word engraved on a stone on page 20 must later be entered on page 90 to unlock an event or hidden feature.

##### School or HR clocking  or notification systems
A student or employee enters their ID number or employee number and receives a personalized response.

**Example:**
Input: Badge Number: A6E

Output: "Happy Birthday, Johnny!"

### Methodology:

The idea originated from an exercise using **if/else** conditions. This first block of code was written entirely by hand.

**OpenCode** was then used to complement the existing implementation to supress the usage of the Enter key to add info, and the **+**, **-**, ******* ******* and / symbol keys, resulting (discovering) in a low-level programming approach.

For the graphical interface, **Claude** was used. Version A will feature a **glassmorphism** aesthetic, while Version B will aim to replicate the display of an older **Zebra** or **Telson** handheld scanner, using an LCD-style interface with gray and green tones. 
The Python graph .package is Pyside6.

### Future Steps

Currently, only the console (CLI) versions are available, while the graphical interface is still under development.



