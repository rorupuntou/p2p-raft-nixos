{ config, lib, pkgs, ... }:

with lib; {
  options.services.p2p-raft = {
    enable = mkEnableOption "P2P RAFT: Bare-metal mitigation against Economic DoS via socket exhaustion";
    
    rpcPort = mkOption {
      type = types.port;
      default = 9933;
      description = "Target RPC/P2P port used by the local validator node.";
    };
    
    rateLimit = mkOption {
      type = types.str;
      default = "10/second";
      description = "Strict nftables rate limit threshold to drop malicious asymmetric payloads.";
    };
  };

  config = mkIf config.services.p2p-raft.enable {
    networking.firewall.enable = true;
    networking.nftables.enable = true;
    
    networking.nftables.ruleset = ''
      table inet p2p_raft_filter {
        chain input {
          type filter hook input priority 0; policy accept;
          tcp dport ${toString config.services.p2p-raft.rpcPort} ct state new limit rate over ${config.services.p2p-raft.rateLimit} drop
        }
      }
    '';
  };
}
