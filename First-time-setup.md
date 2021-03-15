- [Collaborative Python challenges](#collaborative-python-challenges)
  - [Links for the meeting on Saturday, March 13 @ 10AM PST](#links-for-the-meeting-on-saturday-march-13--10am-pst)
  - [Anatomy of this repo](#anatomy-of-this-repo)
  - [Challenge sources to be implemented in the future](#challenge-sources-to-be-implemented-in-the-future)
  - [First-time setup](#first-time-setup)
    - [Install Python 3.8.8](#install-python-388)
    - [Install PowerShell 7.1.3](#install-powershell-713)
    - [Install Git](#install-git)
    - [Install VSCode and clone this repo](#install-vscode-and-clone-this-repo)
    - [Install recommended extensions and set up environment](#install-recommended-extensions-and-set-up-environment)
    - [(Optional) GitHub Privacy: Your personal email is exposed by default](#optional-github-privacy-your-personal-email-is-exposed-by-default)

### Install Python 3.8.8

Install Python using the [Python 3.8.8 64-bit installer]. Make sure **not to add Python 3.8 to PATH** as seen below. If you need to see the image below in greater detail, try right-clicking on it and opening it in a new tab.

[Python 3.8.8 64-bit installer]: https://www.python.org/ftp/python/3.8.8/python-3.8.8-amd64.exe

![Python installation screenshots](https://i.imgur.com/5mUiTTU.png)

### Install PowerShell 7.1.3

Download [PowerShell v7.1.3] and install it. The link is an `*.msi` file. Double-click it to install.

[PowerShell v7.1.3]: https://github.com/PowerShell/PowerShell/releases/download/v7.1.3/PowerShell-7.1.3-win-x64.msi

![PowerShell installation screenshot](https://i.imgur.com/TgLRSNr.png)

### Install Git

Install [Git]. Use the following screenshots to guide your installation. Some options may appear slightly different than in these screenshots. That's okay. Just use your best judgement and don't worry about it too much. If you need to see the image below in greater detail, try right-clicking on it and opening it in a new tab.

[Git]: https://git-scm.com/downloads

![Git installation screenshots](https://i.imgur.com/pztSaet.png)

### Install VSCode and clone this repo

Install [VSCode]. I don't have screenshots for this installation process, but it should be pretty straight-forward.

Select the following text with your mouse and **Ctrl+C** to copy it: <https://github.com/blakeNaccarato/python-challenges.git>. You can also get this link on your clipboard by clicking the green "Code" button at [this repo on GitHub], and clicking the clipboard icon for the "HTTPS" option.

![GitHub dialog screenshot](https://i.imgur.com/vjr9P0L.png)

Open VSCode. Press **Ctrl+Shift+P** to bring up the *Command Palette*, and begin typing "Clone" until "Git: Clone" surfaces in the dialog box. Select that option (with the arrow keys, if needed) and press **Enter**. Press **Ctrl+V** to paste the link in the dialog box with the greyed-out text saying "Provide repository URL or pick a repository source." Press **Enter** to confirm the action. Choose anywhere on your local drive (*not in cloud storage like OneDrive or Google Drive*) to put the project. It will go into a subfolder named `python-challenges`. When prompted, click "Open" in the dialog box to open the folder in VSCode, as seen below.

If you are not automatically prompted to log in to GitHub on VSCode when you attempt this action, then follow [this guide] to log in.

![VSCode clone screenshot](https://i.imgur.com/v6cD3sW.png)

[VSCode]: https://code.visualstudio.com/
[this guide]: https://code.visualstudio.com/docs/editor/github

### Install recommended extensions and set up environment

The `.vscode/extensions.json` file recommends certain extensions for this workspace. To install them, click the "Extensions" sidebar button (step 1 below), type `@recommended` in the search bar (2), and then click the cloud icon (3) to install all recommended extensions. After all extensions are installed, you will probably need to reload the VSCode window by pressing **Ctrl+Shift+P** and typing "Developer: Reload window". You may also click the "Reload required" button that pops up on relevant extensions.

![test](https://i.imgur.com/BcLnV2v.png)

Finally, press **CTRL+\`** (that's a "backtick", near the top-left of your keyboard) to pull up the "Integrated Terminal". This gives you a PowerShell terminal in which to execute commands in the current environment. Enter `.\setup.ps1` to set up your Python environment. VSCode may prompt you to "activate" the environment. Click "Yes" if prompted.

### (Optional) GitHub Privacy: Your personal email is exposed by default

This one is optional. Any contributions you make to repositories on GitHub will expose your personal email address. If you want to use a GitHub-specific email address instead, configure the options below.

![GitHub Emails dialog](https://i.imgur.com/HHgykW5.png)
