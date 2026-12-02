{ ... }:

{
  programs.waybar.style = ''
    @define-color black    #1d2021;
    @define-color gray     #56595a;
    @define-color border   #32332f;
    @define-color white    #d4be98;
    @define-color blue     #7daea3;
    @define-color cyan     #89b482;
    @define-color green    #a9b665;
    @define-color yellow   #d8a657;
    @define-color red      #ea6962;

    * { font-feature-settings: "tnum"; }

    window#waybar {
      font-family: sans-serif, "MonaspiceNe Nerd Font Propo";
      font-size: 12.5pt;
      background: @black;
      color: @white;
      border-bottom: 1px solid lighter(@black);
    }

    /* Tags */
    #tags button {
      color: @gray;
      padding: 0 5px;
      margin: 0 5px;
      min-width: 12px;
      min-height: 0;
      border-radius: 0;
      transition: none;
    }

    #tags button.focused {
      padding-top: 4px;
      margin-bottom: 2px;
      border-bottom: 2px solid;
    }

    #tags button:hover { background: transparent; }
    #tags button.occupied { color: @white; }
    #tags button.occupied.focused { border-bottom-color: @blue; }
    #tags button.urgent { color: @red; }

    /* Icon size tweaks */
    #tags button:nth-child(1) {
      font-size: 11.5pt;
      font-family: "Symbols Nerd Font";
    }

    #tags button:nth-child(4) { font-size: 14pt; }
    #tags button:nth-child(5) { font-size: 13pt; }

    /* Hidden tags */
    #tags button:nth-child(n + 6):nth-child(-n + 9) {
      color: transparent;
      margin: 0 -99px;
    }

    /* Visible hidden-tags */
    #tags button:nth-child(n + 6):nth-child(-n + 9).occupied,
    #tags button:nth-child(n + 6):nth-child(-n + 9).focused {
      padding: 0 3px;
      margin: 0 8px;
      min-width: 12px;
    }

    #tags button:nth-child(n + 6):nth-child(-n + 9).focused {
      color: @gray;
      padding-top: 4px;
      margin-bottom: 2px;
    }

    #tags button:nth-child(n + 6):nth-child(-n + 9).occupied,
    #tags button:nth-child(n + 6):nth-child(-n + 9).occupied.focused {
      color: @white;
    }

    /* Modules */
    #clock { font-weight: bold; }

    #custom-cheatsheet {
      font-size: 17pt;
      padding-left: 13px;
    }

    #custom-screenshare {
      color: @black;
      font-size: 13pt;
      padding: 0 6px;
      margin: 3px 10px 4px;
      background: #e78a4e;
      border-radius: 7px;
    }

    #processes { margin-right: 2px; }

    #tray {
      padding-left: 2px;
      padding-right: 2px;
    }

    #custom-statusbar {
      font-size: 13pt;
      padding-left: 18px;
    }

    #custom-nightlight {
      font-size: 13pt;
      padding-left: 22px;
      padding-right: 18px;
    }

    #systools {
      background: #292c2d;
      padding: 0 4px 0 10px;
      border-radius: 7px;
      margin: 3px 12px 4px 0px;
    }

    #network { padding-right: 22px; }

    #bluetooth {
      font-size: 13pt;
      padding-right: 20px;
    }

    #pulseaudio {
      font-size: 14.5pt;
      padding-right: 12px;
    }

    /* Battery */
    #battery {
      font-size: 16pt;
      padding-right: 11px;
    }

    #battery.critical {
      color: @red;
      font-weight: bold;
    }

    #battery.low { color: @yellow; }
    #battery.charging { color: @cyan; }
    #battery.full { color: @green; }

    #layout {
      font-family: monospace;
      font-size: 11.5pt;
      font-weight: bold;
      color: gray;
      background: darker(@black);
      border-radius: 7px;
      padding: 0 4px;
      margin: 3px 4px 4px 0;
    }
  '';
}
