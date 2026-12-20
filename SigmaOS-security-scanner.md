# SigmaOS-security-scanner

Security vulnerability scanner for SigmaOS.

## Features

- **Scan Types**: System, packages, config, network, services
- **Vulnerability Database**: CVE and security advisory tracking
- **Severity Levels**: Critical, high, medium, low, info
- **Packages**: Scan installed packages for known vulnerabilities
- **Config Files**: Scan for insecure configurations
- **Network**: Check for open ports, weak ciphers
- **Services**: Identify insecure service configurations
- **Fix Recommendations**: Suggested remediation steps
- **History**: Scan results history with comparison
- **JSON Persistence**: `$XDG_STATE_HOME/sigmaos/security-scanner.json`

## CLI

```
sigmaos-security-scanner scan <type>
sigmaos-security-scanner list-results
sigmaos-security-scanner get-result <id>
sigmaos-security-scanner by-severity <level>
sigmaos-security-scanner history
sigmaos-security-scanner path
```

## See Also
- [Registry entry](Component-SigmaOS-security-scanner)

- [SigmaOS-audit-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-audit-manager)
- [SigmaOS-firewall-manager](https://github.com/AaryanSinghChauhan09/SigmaOS-firewall-manager)
- [SigmaOS-selinux](https://github.com/AaryanSinghChauhan09/SigmaOS-selinux)
