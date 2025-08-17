# cloudstarter-kit

cloudstarter-kit/
├── modules/
│   ├── ec2-web-app/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── README.md
│   ├── iam-oidc-role/
│   │   ├── main.tf
│   │   ├── trust-policy.json
│   │   ├── variables.tf
│   │   └── README.md
│   └── terraform-bootstrap/
│       ├── backend.tf
│       ├── provider.tf
│       └── README.md
├── workflows/
│   └── terraform-ci.yml
├── scripts/
│   ├── deploy-images.sh
│   └── deploy-images.py
├── docs/
│   ├── setup-guide.md
│   └── architecture-diagram.png
├── LICENSE
├── README.md
└── .gitignore
