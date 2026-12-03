# API index: PackageService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (8 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_package_service.html

| Returns | Method | Parameters |
|---|---|---|
| `PackageDeploymentResult` | `DeployPackage` | string sessionId, Deployment deployment |
| `byte[]` | `ExportPackageToBytes` | string sessionId, SpaPackageIdentity packageIdentity |
| `byte[]` | `ExportPackageToBytes2` | string sessionId, SpaPackageIdentity packageIdentity, PackageDeploymentIdentity deploymentIdentity |
| `void` | `ExportPackageToFile` | string sessionId, SpaPackageIdentity packageIdentity, string fileLocationToSave |
| `void` | `ExportPackageToFile2` | string sessionId, SpaPackageIdentity packageIdentity, PackageDeploymentIdentity deploymentIdentity, string fileLocationToSave |
| `SpaPackageImportResult` | `ImportPackageFromBytes` | string sessionId, byte[] packageData, SpaPackageImportOptions3 importOptions |
| `PackageImportResult` | `ImportPackageFromFile` | string sessionId, string packageDataPath, SpaPackageImportOptions3 importOptions |
| `void` | `RollbackPackage` | string sessionId, Agility.Sdk.Model.Package.RollbackLog rollbackLog |
