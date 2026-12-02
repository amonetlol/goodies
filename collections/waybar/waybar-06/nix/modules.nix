{ ... }:

{
  programs.waybar.settings.mainBar = {
    "river/tags" = {
      num-tags = 9;
      disable-click = true;
      disable-scroll = true;
      all-outputs = false;
      tag-labels = [
        ""
        ""
        ""
        ""
        ""
        "⁶ "
        "⁷ "
        "⁸ "
        "⁹ "
      ];
    };

    clock = {
      format = "{:%a  %H:%M}";
      format-alt = "{:%d %b  %Y}";
      tooltip = false;
      interval = 60;
    };

    "custom/cheatsheet" = {
      format = "󰮫";
      tooltip-format = "Keybind reference ( 󰘳  + / )";
      on-click = "pidof rofi && pkill rofi || river-sheet";
    };

    "custom/screenshare" = {
      exec = "ss-icon";
      return-type = "json";
      interval = 2;
    };

    "group/systools" = {
      orientation = "inherit";
      modules = [
        "group/processes"
        "network"
        "bluetooth"
        "pulseaudio"
      ];
    };

    "group/processes" = {
      orientation = "inherit";
      drawer = {
        transition-duration = 300;
        children-class = "tray-group-item";
      };
      modules = [
        "custom/expander"
        "tray"
        "custom/statusbar"
        "custom/nightlight"
      ];
    };

    "custom/expander" = {
      format = " ";
      tooltip = false;
      on-scroll-up = "";
      on-scroll-down = "";
      on-scroll-left = "";
      on-scroll-right = "";
    };

    tray = {
      icon-size = 18;
      spacing = 16;
      reverse-direction = true;
    };

    "custom/statusbar" = {
      format = "󱔓";
      on-click = "pkill waybar";
      tooltip-format = "Toggle status bar ( 󰘳  + B )";
    };

    "custom/nightlight" = {
      format = "󱩌";
      on-click = "pidof gammastep && pkill gammastep || gammastep -O 4000";
      tooltip-format = "Toggle nightlight ( 󰘳 󰘶  + N )";
    };

    bluetooth = {
      format = "{icon}";
      format-on = "󰂯";
      format-off = "󰂲";
      on-click = "pidof bluetui && pkill bluetui || exec foot -e bluetui";
      tooltip-format = "{device_alias} ({device_battery_percentage}%)";
    };

    network = {
      format = "{icon}";
      format-icons = [
        "󰤟"
        "󰤢"
        "󰤥"
        "󰤨"
      ];
      format-disconnected = "󰤭";
      format-ethernet = "󰈀";
      tooltip-format = "{essid} ({signalStrength}%)";
      on-click = "pidof impala && pkill impala || exec foot -e impala";
    };

    pulseaudio = {
      format = "{icon}";
      format-muted = "󰖁";
      format-icons.default = [
        "󰝟"
        "󰖀"
        "󰖀"
        "󰕾"
      ];
      on-click = "pidof wiremix && pkill wiremix || exec foot -e wiremix";
      tooltip-format = "{desc} ({volume}%)";
    };

    battery = {
      format = "{icon}";
      tooltip-format = "{timeTo}";
      rotate = 270;
      format-icons = [
        "󰂎"
        "󰁺"
        "󰁻"
        "󰁼"
        "󰁽"
        "󰁾"
        "󰁿"
        "󰂀"
        "󰂁"
        "󰂂"
        "󰁹"
      ];
      states = {
        good = 80;
        low = 30;
        critical = 19;
      };
    };

    "river/layout".on-click = "riverctl send-layout-cmd wideriver '--layout-toggle'";
  };
}
