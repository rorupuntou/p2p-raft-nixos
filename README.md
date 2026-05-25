# P2P-RAFT: Resource Asymmetry Forensics Tool for NixOS Validators

## Abstract
P2P-RAFT provides a bare-metal, zero-dependency diagnostic framework to audit P2P network nodes for Economic Denial of Service (DoS) and computational asymmetry vulnerabilities. It includes a Python-based forensic script to stress-test local RPC ports and a declarative NixOS module enforcing strict kernel-level rate limiting (`nftables`).

## The Problem: Economic DoS in P2P Infrastructure
Validator nodes frequently suffer from resource asymmetry: an attacker expends minimal resources to open concurrent sockets or inject malicious payloads, forcing the target hardware to exhaust its file descriptors or CPU cycles. Relying on reverse proxies (e.g., NGINX) or containerization (e.g., Docker) introduces unnecessary overhead and broadens the attack surface.

## The Solution: Declarative Bare-Metal Mitigation
P2P-RAFT isolates the mitigation at the OS kernel level. 
1. **Auditing (`src/`):** White-hat forensics scripts simulate socket exhaustion on local forks without compromising OPSEC.
2. **Hardening (`nix/`):** A reproducible NixOS module drops malicious asymmetric payloads using native `nftables`, ensuring infrastructure resilience without third-party dependencies.

## Usage
Include the Nix module in your `flake.nix` or `configuration.nix`:
```nix
imports = [ ./nix/p2p-hardening.nix ];
services.p2p-raft = {
  enable = true;
  rpcPort = 9933;
  rateLimit = "10/second";
};
# p2p-raft-nixos
