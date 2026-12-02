{ ... }:

{
  imports = [
    ./modules.nix
    ./style.nix
  ];

  programs.waybar = {
    enable = true;
    systemd.enable = false;

    # Top-level configuration
    settings.mainBar = {
      layer = "top";
      position = "top";
      height = 32;
      spacing = 0;

      # Tag indicator
      modules-left = [
        "river/tags"
      ];

      modules-center = [
        "clock"
        "custom/cheatsheet"
      ];

      # System information and clock
      modules-right = [
        "custom/screenshare"
        "group/systools"
        "battery"
        "river/layout"
      ];
    };
  };
}
