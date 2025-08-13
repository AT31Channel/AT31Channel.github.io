# Section 2: Preparation Steps - Images Directory

## 📁 Directory Structure

```
2-setup/
├── 2.1-iam-roles/                    # IAM Roles Creation Images
│   ├── glue-service-role/           # Glue Service Role screenshots
│   ├── sagemaker-execution-role/    # SageMaker Execution Role screenshots
│   ├── lambda-execution-role/       # Lambda Execution Role screenshots
│   ├── lake-formation-service-role/ # Lake Formation Service Role screenshots
│   └── role-verification/           # Role verification screenshots
├── 2.2-s3-data-lake/                # S3 Data Lake Setup Images
│   ├── bucket-creation/             # S3 bucket creation steps
│   ├── bucket-configuration/        # Bucket settings and properties
│   ├── bucket-policies/             # Bucket policy configuration
│   ├── folder-structure/            # Folder organization screenshots
│   └── bucket-verification/         # Bucket verification steps
├── 2.3-sample-data/                 # Sample Data Upload Images
│   ├── data-generation/             # Python script execution
│   ├── data-upload/                 # AWS CLI upload process
│   ├── s3-console-upload/           # S3 Console upload steps
│   ├── data-verification/           # Data verification screenshots
│   └── file-examples/               # Sample file content screenshots
└── 2.4-service-verification/        # Service Verification Images
    ├── iam-verification/            # IAM role verification
    ├── s3-verification/             # S3 bucket verification
    ├── data-verification/           # Data upload verification
    ├── service-connectivity/        # Service connectivity tests
    └── verification-scripts/        # Script execution screenshots
```

## 🖼️ Image Guidelines

### 📏 Image Standards:
- **Format**: PNG (preferred) or JPG
- **Size**: Max 1200px width for screenshots
- **Quality**: High resolution for clarity
- **Background**: White or transparent
- **Style**: Consistent with AWS documentation

### 🏷️ Naming Convention:
- **Descriptive names**: `iam-role-creation-step1.png`
- **Sequential numbering**: `s3-bucket-setup-01.png`, `s3-bucket-setup-02.png`
- **Language suffix**: `dashboard-en.png`, `dashboard-vi.png`

### 📝 Markdown Reference:
```markdown
![Description](/images/2-setup/2.1-iam-roles/glue-service-role/role-creation-step1.png)
```

## 📋 Image Checklist by Section

### 2.1 IAM Roles:
- [ ] AWS Console IAM dashboard
- [ ] Role creation wizard steps
- [ ] Trust policy configuration
- [ ] Permission policy attachment
- [ ] Role summary and verification

### 2.2 S3 Data Lake:
- [ ] S3 Console dashboard
- [ ] Bucket creation wizard
- [ ] Bucket properties configuration
- [ ] Bucket policy editor
- [ ] Folder structure creation

### 2.3 Sample Data:
- [ ] Python script execution
- [ ] Generated data files
- [ ] AWS CLI upload commands
- [ ] S3 Console upload interface
- [ ] Data verification in S3

### 2.4 Service Verification:
- [ ] IAM role verification commands
- [ ] S3 bucket access tests
- [ ] Data integrity checks
- [ ] Service connectivity tests
- [ ] Verification script results

## 🎯 Usage Tips

1. **Consistent Screenshots**: Use same browser/console theme
2. **Clear Annotations**: Add arrows and highlights where needed
3. **Step-by-Step**: Capture each important step
4. **Error Examples**: Include common error scenarios
5. **Success Indicators**: Show successful completion states
