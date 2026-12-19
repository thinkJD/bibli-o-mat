{
  description = "bibli-o-mat";

  inputs = {
    flake-utils.url = "github:numtide/flake-utils";
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        python = pkgs.python3;
      in
      {
        packages.default = python.pkgs.buildPythonApplication {
          pname = "bibli-o-mat";
          version = (builtins.fromTOML (builtins.readFile ./pyproject.toml)).project.version;
          pyproject = true;
          src = self;
          build-system = [ python.pkgs.hatchling ];
          dependencies = with python.pkgs; [ requests typer tinydb rich mcp ];
          pythonImportsCheck = [ "bibli_o_mat.send_mail" "bibli_o_mat.mcp_server" ];
          meta.mainProgram = "bibli-o-mat";
        };

        devShells.default = pkgs.mkShell {
          packages = [ python pkgs.uv ];
        };
      });
}
