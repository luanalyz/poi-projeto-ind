# E3 — validação manual dos alertas do GLITCH

76 alertas (até 10 por smell, seed 2205). Rotular em `validacao-glitch.csv` (colunas `vp_fp` = VP|FP e `justificativa`). Este .md é só para leitura.

## 1. `sec_https` — HoussemDellai/terraform-course : `95_migrate_deprecated/new.tf`:16
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'https_only'. · `app azurerm_linux_web_app`

```hcl
     13 | }
     14 | 
     15 | # New supported resource type
>>   16 | resource "azurerm_linux_web_app" "app" {
     17 |   name                = "mywebapp-01357"
     18 |   resource_group_name = azurerm_resource_group.rg.name
     19 |   location            = azurerm_service_plan.plan.location
     20 |   service_plan_id     = azurerm_service_plan.plan.id
     21 | 
     22 |   site_config {
```

## 2. `sec_susp_comm` — googlecloudrobotics/core : `src/bootstrap/cloud/terraform/workload-identity.tf`:41
provedor gcp · tipo producao

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# cert-manager-google-cas-issuer`

```hcl
     38 | # Note: the policy in service-account.tf allows the token-vendor to create
     39 | # new tokens for the robot-service@ service account.
     40 | 
>>   41 | # cert-manager-google-cas-issuer
     42 | ################################
     43 | 
     44 | ###
     45 | # The following resources enable Google's Certificate Authority Service (CAS) support.
     46 | # They are required to access the CAS service to generate certificates for cluster resources.
     47 | ###
```

## 3. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:80
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     77 | 
     78 | resource "aws_ecr_repository" "ictf_dispatcher" {
     79 |   name = "ictf_dispatcher"
>>   80 |   image_tag_mutability = "MUTABLE"
     81 |   # We create the repository only if we didn't pre populate the registry before 
     82 |   count = var.dispatcher_registry_repository_url != "" ? 0 : 1
     83 |   
     84 |   provisioner "local-exec" {
     85 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_dispatcher" 
     86 |   }
```

## 4. `sec_susp_comm` — kvietmeier/Terraform : `azure/CoreInfra/aadds/aadds.main.tf`:70
provedor azure · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `###    An AAD DS Instance needs a vnet and subnet that you later peer to.`

```hcl
     67 | 
     68 | ###===================================================================================###
     69 | ###    Networking Section
>>   70 | ###    An AAD DS Instance needs a vnet and subnet that you later peer to.
     71 | ###===================================================================================###
     72 | 
     73 | # Create a vnet with DNS servers - required for the Domain Services
     74 | resource "azurerm_virtual_network" "aadds-vnet" {
     75 |   name                = "${var.prefix}-vnet"
     76 |   address_space       = "${var.vnet_cidr}"
```

## 5. `sec_hard_pass` — tetrateio/tetrate-service-bridge-sandbox : `modules/tsb/mp/main.tf`:98
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded password - Developers should not reveal sensitive information in the source code. (CWE-259) · `db_password: "ts…(21)"`

```hcl
     95 |     es_password = var.es_password
     96 |     # demo db profile
     97 |     db_username = "tsb"
>>   98 |     db_password = "ts…(21)"
     99 |     # demo ldap profile
    100 |     ldap_binddn       = "cn=admin,dc=tetrate,dc=io"
    101 |     ldap_bindpassword = "admin"
    102 |   })]
    103 |   set {
    104 |     name  = "secrets.tsb.cert"
```

## 6. `sec_susp_comm` — tetrateio/tetrate-service-bridge-sandbox : `infra/gcp/main.tf`:2
provedor azure · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `/* https://github.com/hashicorp/terraform-provider-google/issues/7325`

```hcl
      1 | provider "google" {
>>    2 | /* https://github.com/hashicorp/terraform-provider-google/issues/7325
      3 |   default_labels = {
      4 |   } */
      5 | }
      6 | resource "random_string" "random_prefix" {
      7 |   length  = 4
      8 |   special = false
```

## 7. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/rhel/ec2.tf`:17
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user        = "ec2-user"`

```hcl
     14 | 
     15 |     connection {
     16 |       type        = "ssh"
>>   17 |       user        = "ec2-user"
     18 |       private_key = file("~/Downloads/AWS_keys/test.pem")
     19 |       host        = self.public_dns
     20 |     }
     21 |   }
     22 | }
     23 | 
```

## 8. `sec_invalid_bind` — usdigitalresponse/univaf : `terraform/deprecated/security.tf`:20
provedor aws · tipo producao

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_blocks = ["0.0.0.0/0"]`

```hcl
     17 |     protocol    = "tcp"
     18 |     from_port   = 443
     19 |     to_port     = 443
>>   20 |     cidr_blocks = ["0.0.0.0/0"]
     21 |   }
     22 | 
     23 |   egress {
     24 |     protocol    = "-1"
     25 |     from_port   = 0
     26 |     to_port     = 0
```

## 9. `sec_susp_comm` — kvietmeier/Terraform : `azure/VMs/linuxvm/linuxvm.main.tf`:183
provedor azure · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `/* https://github.com/hashicorp/terraform-provider-aws/issues/10977`

```hcl
    180 |   }
    181 | }
    182 | 
>>  183 | /* https://github.com/hashicorp/terraform-provider-aws/issues/10977
    184 | resource "null_resource" "testinstance" {
    185 |   depends_on = [aws_eip.ip-test-env, aws_instance.testinstance]
    186 |   provisioner "remote-exec" {
    187 |     connection {
    188 |       type        = "ssh"
    189 |       host        = aws_eip.ip-test-env.public_ip
```

## 10. `sec_https` — ita-social-projects/OoS-Backend : `Terraform/GCP/k8s/variables.tf`:86
provedor gcp · tipo exemplo-tutorial

GLITCH: Use of HTTP without TLS - The developers should always favor the usage of HTTPS. (CWE-319) · `default = "http://elasticsearch-master.default.svc.cluster.local:9200"`

```hcl
     83 | 
     84 | variable "elastic_url" {
     85 |   type    = string
>>   86 |   default = "http://elasticsearch-master.default.svc.cluster.local:9200"
     87 | }
     88 | 
```

## 11. `sec_weak_crypt` — jeremyhahn/hashkube : `vault/vault-admin2.tf`:149
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key2}"))}"`

```hcl
    146 |   bucket = "${aws_s3_bucket.vault_bucket_admin2.id}"
    147 |   key    = "${var.vault_pgp_key2}"
    148 |   source = "${path.module}/keys/${var.vault_pgp_key2}"
>>  149 |   etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key2}"))}"
    150 | }
```

## 12. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/rke/example.tf`:5
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user    = "ubuntu"`

```hcl
      2 | resource "rke_cluster" "cluster" {
      3 |   nodes {
      4 |     address = "1.2.3.4"
>>    5 |     user    = "ubuntu"
      6 |     role    = ["controlplane", "worker", "etcd"]
      7 |     ssh_key = file("~/.ssh/id_rsa")
      8 |   }
      9 | }
```

## 13. `sec_hard_user` — HoussemDellai/terraform-course : `11_vm_win_bastion/main.tf`:54
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `admin_username        = "houssem"`

```hcl
     51 |   resource_group_name   = azurerm_resource_group.rg.name
     52 |   network_interface_ids = [azurerm_network_interface.vm.id]
     53 |   size                  = "Standard_DS1_v2"
>>   54 |   admin_username        = "houssem"
     55 |   admin_password        = "@A…(12)"
     56 | 
     57 |   os_disk {
     58 |     name                 = "myOsDisk"
     59 |     caching              = "ReadWrite"
     60 |     storage_account_type = "Standard_LRS"
```

## 14. `sec_susp_comm` — felix-lessoer/elastic-terraform-examples : `AWS/terraform/cloud_formation.tf`:14
provedor aws · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `#     QSS3KeyPrefix = "saas-elastic-cloud/"`

```hcl
     11 | #     PublicSubnet1ID = "subnet-00f145e4ab29d2d0c"
     12 | #     PublicSubnet2ID = "subnet-00f145e4ab29d2d0c"
     13 | #     QSS3BucketName = "mp-saas-integrations"
>>   14 | #     QSS3KeyPrefix = "saas-elastic-cloud/"
     15 | #     Region = "us-east-1"
     16 | #     RemoteAccessCIDR = "172.31.0.0/16"
     17 | #     RootVolumeSize = "10"
     18 | #     SecretName = "arn:aws:secretsmanager:us-east-1:644184947617:secret:ec_pme_dev_api_key-UCoLzg"
     19 | #     VPCID = "vpc-0a8d055883d1a19ac"
     20 | #   }
```

## 15. `sec_weak_crypt` — diavbolo/realtime-costs : `kinesis.tf`:364
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `md5: md5(local_file.kinesis_firehose.content)`

```hcl
    361 |   depends_on = [aws_iam_role_policy_attachment.attach_kinesis_policy_to_kinesis_role, aws_kinesis_stream.kinesis, aws_glue_catalog_table.ec2_streams_schema]
    362 | 
    363 |   triggers = {
>>  364 |     md5              = md5(local_file.kinesis_firehose.content)
    365 |     kinesis_ec2_name = local.kinesis_ec2_name
    366 |   }
    367 | 
    368 |   provisioner "local-exec" {
    369 |     command = "${path.module}/resources/scripts/kinesis-firehose.sh create ${self.triggers.kinesis_ec2_name} ${local_file.kinesis_firehose.filename}"
    370 |   }
```

## 16. `sec_weak_crypt` — primait/nuvola : `assets/demos/demo1/s3/main.tf`:18
provedor aws · tipo ctf-inseguro · pasta exemplo

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag   = filemd5("${path.module}/flag.txt")`

```hcl
     15 |   bucket = aws_s3_bucket.bucket.id
     16 |   key    = "flag.txt"
     17 |   source = "${path.module}/flag.txt"
>>   18 |   etag   = filemd5("${path.module}/flag.txt")
     19 | }
```

## 17. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:36
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     33 | 
     34 | resource "aws_ecr_repository" "ictf_scoreboard" {
     35 |   name = "ictf_scoreboard"
>>   36 |   image_tag_mutability = "MUTABLE"
     37 |   # We create the repository only if we didn't pre populate the registry before 
     38 |   count = var.scoreboard_registry_repository_url != "" ? 0 : 1
     39 |   
     40 |   provisioner "local-exec" {
     41 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_scoreboard" 
     42 |   }
```

## 18. `sec_https` — HoussemDellai/terraform-course : `21_data_sources/main.tf`:6
provedor azure · tipo exemplo-tutorial

GLITCH: Use of HTTP without TLS - The developers should always favor the usage of HTTPS. (CWE-319) · `url = "http://ifconfig.me"`

```hcl
      3 | #----------------------------------------------------------------
      4 | 
      5 | data "http" "my_ip" {
>>    6 |   url = "http://ifconfig.me"
      7 | }
      8 | 
      9 | output "myIp" {
     10 |   value = data.http.my_ip.body
     11 | }
     12 | 
```

## 19. `sec_invalid_bind` — usdigitalresponse/univaf : `terraform/security.tf`:27
provedor aws · tipo producao

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_blocks = ["0.0.0.0/0"]`

```hcl
     24 |     protocol    = "-1"
     25 |     from_port   = 0
     26 |     to_port     = 0
>>   27 |     cidr_blocks = ["0.0.0.0/0"]
     28 |   }
     29 | }
     30 | 
     31 | # Traffic to the ECS cluster should only come from the ALB
     32 | resource "aws_security_group" "ecs_tasks" {
     33 |   name        = "cb-ecs-tasks-security-group"
```

## 20. `sec_weak_crypt` — diavbolo/realtime-costs : `kinesis.tf`:473
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `md5: md5(local_file.kinesis_studio.content)`

```hcl
    470 |   depends_on = [aws_iam_role_policy_attachment.attach_kinesis_studio_policy_to_kinesis_studio_role, aws_kinesis_stream.kinesis, aws_glue_catalog_table.ec2_streams_schema]
    471 | 
    472 |   triggers = {
>>  473 |     md5                 = md5(local_file.kinesis_studio.content)
    474 |     kinesis_studio_name = local.kinesis_studio_name
    475 |   }
    476 | 
    477 |   provisioner "local-exec" {
    478 |     command = "${path.module}/resources/scripts/kinesis-studio.sh create ${self.triggers.kinesis_studio_name} ${local_file.kinesis_studio.filename}"
    479 |   }
```

## 21. `sec_weak_crypt` — heldersepu/hs-scripts : `TerraForm/regional/bucket22.tf`:20
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag     = filemd5("${path.module}/data/${each.value}")`

```hcl
     17 |   bucket   = aws_s3_bucket.sample_bucket2222.bucket
     18 |   key      = each.value
     19 |   content  = data.template_file.data[each.value].rendered
>>   20 |   etag     = filemd5("${path.module}/data/${each.value}")
     21 | }
     22 | 
     23 | data "template_file" "data" {
     24 |   for_each = fileset("${path.module}/data", "**/*")
     25 |   template = file("${path.module}/data/${each.value}")
     26 |   vars = {
```

## 22. `sec_integrity_policy` — tetrateio/tetrate-service-bridge-sandbox : `modules/aws/base/main.tf`:57
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'image_tag_mutability'. · `tsb aws_ecr_repository`

```hcl
     54 |   upper   = false
     55 | }
     56 | 
>>   57 | resource "aws_ecr_repository" "tsb" {
     58 |   name                 = replace("tsbecr${var.name_prefix}${random_string.random.result}","-","")
     59 |   image_scanning_configuration {
     60 |     scan_on_push = true
     61 |   }
     62 | 
     63 |   tags = {
```

## 23. `sec_invalid_bind` — ita-social-projects/OoS-Backend : `Terraform/Azure/asql/main.tf`:36
provedor gcp · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `start_ip_address    = "0.0.0.0"`

```hcl
     33 |   name                = "allow-azure-services-${var.random_number}"
     34 |   resource_group_name = var.rg_name
     35 |   server_name         = azurerm_sql_server.db.name
>>   36 |   start_ip_address    = "0.0.0.0"
     37 |   end_ip_address      = "0.0.0.0"
     38 | }
     39 | 
     40 | resource "azurerm_sql_virtual_network_rule" "subnet" {
     41 |   name                = "allow-subnet-${var.random_number}"
     42 |   resource_group_name = var.rg_name
```

## 24. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/ec2_ubuntu.tf`:124
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user        = "ubuntu"`

```hcl
    121 | 
    122 |     connection {
    123 |       type        = "ssh"
>>  124 |       user        = "ubuntu"
    125 |       private_key = file("~/Downloads/AWS_keys/test.pem")
    126 |       host        = self.public_dns
    127 |     }
    128 |   }
    129 | 
    130 |   provisioner "local-exec" {
```

## 25. `sec_invalid_bind` — DragonSecSI/DCTF-2022 : `infra/modules/challs/azure/pwn/network.tf`:18
provedor gcp · tipo ctf-inseguro

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `except = [`

```hcl
     15 |       to {
     16 |         ip_block {
     17 |           cidr = "0.0.0.0/0"
>>   18 |           except = [
     19 |             "0.0.0.0/8",
     20 |             "10.0.0.0/8",
     21 |             "100.64.0.0/10",
     22 |             "127.0.0.0/8",
     23 |             "169.254.0.0/16",
     24 |             "172.16.0.0/12",
```

## 26. `sec_hard_pass` — HoussemDellai/terraform-course : `50_tf_azure_ad/main.tf`:17
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded password - Developers should not reveal sensitive information in the source code. (CWE-259) · `password            = "Se…(15)"`

```hcl
     14 |   user_principal_name = "houssem@houssemdellai.onmicrosoft.com"
     15 |   display_name        = "Houssem Dellai"
     16 |   mail_nickname       = "Houssem"
>>   17 |   password            = "Se…(15)"
     18 | }
     19 | 
     20 | resource "azuread_group" "group" {
     21 |   name    = "MyTerraformGroup"
     22 |   members = [
     23 |     azuread_user.user.object_id,
```

## 27. `sec_weak_crypt` — primait/nuvola : `assets/demos/demo2/s3/main.tf`:18
provedor aws · tipo ctf-inseguro · pasta exemplo

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag   = filemd5("${path.module}/flag.txt")`

```hcl
     15 |   bucket = aws_s3_bucket.bucket.id
     16 |   key    = "flag.txt"
     17 |   source = "${path.module}/flag.txt"
>>   18 |   etag   = filemd5("${path.module}/flag.txt")
     19 | }
```

## 28. `sec_weak_crypt` — jeremyhahn/hashkube : `vault/vault-admin3.tf`:148
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key3}"))}"`

```hcl
    145 |   bucket = "${aws_s3_bucket.vault_bucket_admin3.id}"
    146 |   key    = "${var.vault_pgp_key3}"
    147 |   source = "${path.module}/keys/${var.vault_pgp_key3}"
>>  148 |   etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key3}"))}"
    149 | }
```

## 29. `sec_hard_user` — gogorichie/tf-playground : `loggingknowledgebuilding/main.tf`:70
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `admin_username      = "adminuser"`

```hcl
     67 |   resource_group_name = azurerm_resource_group.logdemo.name
     68 |   location            = azurerm_resource_group.logdemo.location
     69 |   size                = "Standard_B4ms"
>>   70 |   admin_username      = "adminuser"
     71 |   admin_password      = random_password.vmpassword.result
     72 |   network_interface_ids = [
     73 |     azurerm_network_interface.logdemo.id,
     74 |   ]
     75 | 
     76 |   os_disk {
```

## 30. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/ec2_ubuntu.tf`:51
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user        = "ubuntu"`

```hcl
     48 | 
     49 |     connection {
     50 |       type        = "ssh"
>>   51 |       user        = "ubuntu"
     52 |       private_key = file("~/Downloads/AWS_keys/test.pem")
     53 |       host        = self.public_dns
     54 |     }
     55 |   }
     56 | 
     57 |   provisioner "file" {
```

## 31. `sec_invalid_bind` — diavbolo/realtime-costs : `networking.tf`:90
provedor aws · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_block     = "0.0.0.0/0"`

```hcl
     87 | resource "aws_route_table" "private_networks" {
     88 |   vpc_id = aws_vpc.main.id
     89 |   route {
>>   90 |     cidr_block     = "0.0.0.0/0"
     91 |     nat_gateway_id = aws_nat_gateway.public_network.id
     92 |   }
     93 | }
```

## 32. `sec_https` — diavbolo/realtime-costs : `data.tf`:5
provedor aws · tipo exemplo-tutorial

GLITCH: Use of HTTP without TLS - The developers should always favor the usage of HTTPS. (CWE-319) · `url = "http://ipv4.icanhazip.com"`

```hcl
      2 | data "aws_caller_identity" "current" {}
      3 | 
      4 | data "http" "myip" {
>>    5 |   url = "http://ipv4.icanhazip.com"
      6 | }
```

## 33. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:91
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     88 | 
     89 | resource "aws_ecr_repository" "ictf_router" {
     90 |   name = "ictf_router"
>>   91 |   image_tag_mutability = "MUTABLE"
     92 |   # We create the repository only if we didn't pre populate the registry before 
     93 |   count = var.router_registry_repository_url != "" ? 0 : 1
     94 |   
     95 |   provisioner "local-exec" {
     96 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_router" 
     97 |   }
```

## 34. `sec_https` — shellphish/ictf-framework : `ares/aws/infrastructure/outputs.tf`:6
provedor aws · tipo ctf-inseguro

GLITCH: Use of HTTP without TLS - The developers should always favor the usage of HTTPS. (CWE-319) · `value = "http://${aws_instance.database.public_ip}/game/delete?secret=${urlencode(file("../../secrets/database-api/secret"))}"`

```hcl
      3 | }
      4 | 
      5 | output "stop_game_url" {
>>    6 |     value = "http://${aws_instance.database.public_ip}/game/delete?secret=${urlencode(file("../../secrets/database-api/secret"))}"
      7 | }
      8 | 
      9 | output "database_public_ip" {
     10 |     value = aws_instance.database.public_ip
     11 | }
     12 | 
```

## 35. `sec_https` — shellphish/ictf-framework : `ares/aws/infrastructure/outputs.tf`:2
provedor aws · tipo ctf-inseguro

GLITCH: Use of HTTP without TLS - The developers should always favor the usage of HTTPS. (CWE-319) · `value = "http://${aws_instance.database.public_ip}/game/insert?secret=${urlencode(file("../../secrets/database-api/secret"))}"`

```hcl
      1 | output "start_game_url" {
>>    2 |     value = "http://${aws_instance.database.public_ip}/game/insert?secret=${urlencode(file("../../secrets/database-api/secret"))}"
      3 | }
      4 | 
      5 | output "stop_game_url" {
      6 |     value = "http://${aws_instance.database.public_ip}/game/delete?secret=${urlencode(file("../../secrets/database-api/secret"))}"
      7 | }
      8 | 
```

## 36. `sec_hard_pass` — heldersepu/hs-scripts : `TerraForm/wordpress/main.tf`:7
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded password - Developers should not reveal sensitive information in the source code. (CWE-259) · `db_password     = "38…(10)"`

```hcl
      4 |   subnet_id       = "subnet-c24689a5"
      5 |   subnet_2_id     = "subnet-29a12a63"
      6 |   jumpbox_ip      = "104.0.169.33/32"
>>    7 |   db_password     = "38…(10)"
      8 |   ec2_public_key  = file("~/.ssh/wordpress.pub")
      9 |   ec2_private_key = file("~/.ssh/wordpress")
     10 | }
```

## 37. `sec_empty_pass` — heldersepu/hs-scripts : `TerraForm/bitbucket/main.tf`:3
provedor aws · tipo exemplo-tutorial

GLITCH: Empty password - An empty password is indicative of a weak password which may lead to a security breach. (CWE-258) · `password = ""`

```hcl
      1 | provider "bitbucket" {
      2 |   username = ""
>>    3 |   password = ""
      4 | }
      5 | 
      6 | locals {
      7 |   owner = ""
      8 | }
      9 | 
```

## 38. `sec_def_admin` — heldersepu/hs-scripts : `TerraForm/win2016/ec2.tf`:43
provedor aws · tipo exemplo-tutorial

GLITCH: Admin by default - Developers should always try to give the least privileges possible. Admin privileges may indicate a security problem. (CWE-250) · `user     = "Administrator"`

```hcl
     40 | 
     41 |     connection {
     42 |       type     = "winrm"
>>   43 |       user     = "Administrator"
     44 |       password = rsadecrypt(self.password_data, file("~/Downloads/AWS_keys/test.pem"))
     45 |       host     = self.public_dns
     46 |       timeout  = "10m"
     47 |       https    = false
     48 |       insecure = true
     49 |     }
```

## 39. `sec_invalid_bind` — tetrateio/tetrate-service-bridge-sandbox : `modules/aws/jumpbox/main.tf`:62
provedor azure · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_blocks = ["0.0.0.0/0"]`

```hcl
     59 |     from_port   = 0
     60 |     to_port     = 0
     61 |     protocol    = "-1"
>>   62 |     cidr_blocks = ["0.0.0.0/0"]
     63 |   }
     64 | }
     65 | 
     66 | resource "aws_iam_role_policy" "jumpbox_iam_policy" {
     67 |   name   = "${var.name_prefix}_jumpbox_policy"
     68 |   role   = aws_iam_role.jumpbox_iam_role.id
```

## 40. `sec_https` — gogorichie/tf-playground : `appservice/main.tf`:30
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'https_only'. · `appserv azurerm_app_service`

```hcl
     27 | 
     28 | }
     29 | 
>>   30 | resource "azurerm_app_service" "appserv" {
     31 |   name                = var.appname
     32 |   location            = var.location
     33 |   resource_group_name = azurerm_resource_group.rg.name
     34 |   app_service_plan_id = azurerm_app_service_plan.asp.id
     35 | 
     36 |   tags = local.tags
```

## 41. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:47
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     44 | 
     45 | resource "aws_ecr_repository" "ictf_scriptbot" {
     46 |   name = "ictf_scriptbot"
>>   47 |   image_tag_mutability = "MUTABLE"
     48 |   # We create the repository only if we didn't pre populate the registry before 
     49 |   count = var.scriptbot_registry_repository_url != "" ? 0 : 1
     50 |   
     51 |   provisioner "local-exec" {
     52 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_scriptbot" 
     53 |   }
```

## 42. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:58
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     55 | 
     56 | resource "aws_ecr_repository" "ictf_teaminterface" {
     57 |   name = "ictf_teaminterface"
>>   58 |   image_tag_mutability = "MUTABLE"
     59 |   # We create the repository only if we didn't pre populate the registry before 
     60 |   count = var.teaminterface_registry_repository_url != "" ? 0 : 1
     61 |   
     62 |   provisioner "local-exec" {
     63 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_teaminterface" 
     64 |   }
```

## 43. `sec_invalid_bind` — shellphish/ictf-framework : `ares/aws/infrastructure/security_groups.tf`:126
provedor aws · tipo ctf-inseguro

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_blocks = ["0.0.0.0/0"]`

```hcl
    123 |         from_port   = 0
    124 |         to_port     = 0
    125 |         protocol    = "-1"
>>  126 |         cidr_blocks = ["0.0.0.0/0"]
    127 |     }
    128 | 
    129 |     tags = {
    130 |         Name = "router_secgrp"
    131 |     }
    132 | }
```

## 44. `sec_weak_crypt` — diavbolo/realtime-costs : `mwaa.tf`:138
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `md5: filemd5("${path.module}/resources/mwaa/requirements.txt")`

```hcl
    135 |   source = "${path.module}/resources/mwaa/requirements.txt"
    136 | 
    137 |   tags = {
>>  138 |     md5 = "${filemd5("${path.module}/resources/mwaa/requirements.txt")}"
    139 |   }
    140 | }
```

## 45. `sec_def_admin` — gogorichie/tf-playground : `loggingknowledgebuilding/main.tf`:70
provedor azure · tipo exemplo-tutorial

GLITCH: Admin by default - Developers should always try to give the least privileges possible. Admin privileges may indicate a security problem. (CWE-250) · `admin_username      = "adminuser"`

```hcl
     67 |   resource_group_name = azurerm_resource_group.logdemo.name
     68 |   location            = azurerm_resource_group.logdemo.location
     69 |   size                = "Standard_B4ms"
>>   70 |   admin_username      = "adminuser"
     71 |   admin_password      = random_password.vmpassword.result
     72 |   network_interface_ids = [
     73 |     azurerm_network_interface.logdemo.id,
     74 |   ]
     75 | 
     76 |   os_disk {
```

## 46. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/ec2_ubuntu.tf`:75
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user        = "ubuntu"`

```hcl
     72 | 
     73 |     connection {
     74 |       type        = "ssh"
>>   75 |       user        = "ubuntu"
     76 |       private_key = file("~/Downloads/AWS_keys/test.pem")
     77 |       host        = self.public_dns
     78 |     }
     79 |   }
     80 | 
     81 |   provisioner "remote-exec" {
```

## 47. `sec_susp_comm` — usdigitalresponse/univaf : `terraform/deprecated/iam.tf`:23
provedor aws · tipo producao

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# todo lock this down`

```hcl
     20 |     effect  = "Allow"
     21 |     actions = ["ecs:RunTask", "iam:PassRole"]
     22 |     resources = [
>>   23 |       "*" # todo lock this down
     24 |     ]
     25 |   }
     26 | }
     27 | 
     28 | # ECS task execution role
     29 | resource "aws_iam_role" "ecs_task_execution_role" {
```

## 48. `sec_def_admin` — heldersepu/hs-scripts : `TerraForm/ec2_win.tf`:30
provedor aws · tipo exemplo-tutorial

GLITCH: Admin by default - Developers should always try to give the least privileges possible. Admin privileges may indicate a security problem. (CWE-250) · `user     = "Administrator"`

```hcl
     27 | 
     28 |     connection {
     29 |       type     = "winrm"
>>   30 |       user     = "Administrator"
     31 |       password = rsadecrypt(self.password_data, file("~/Downloads/AWS_keys/test.pem"))
     32 |       host     = self.public_dns
     33 |       timeout  = "10m"
     34 |       https    = false
     35 |       insecure = true
     36 |     }
```

## 49. `sec_susp_comm` — googlecloudrobotics/core : `src/bootstrap/cloud/terraform/service-account.tf`:93
provedor gcp · tipo producao

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# TODO(rodrigoq): migrate to RBAC and remove roles/container.developer`

```hcl
     90 | resource "google_project_iam_member" "robot-service-kubernetes" {
     91 |   project = data.google_project.project.project_id
     92 | 
>>   93 |   # TODO(rodrigoq): migrate to RBAC and remove roles/container.developer
     94 |   role = var.cr_syncer_rbac == "true" ? "roles/container.clusterViewer" : "roles/container.developer"
     95 | 
     96 |   member = "serviceAccount:${google_service_account.robot-service.email}"
     97 | }
     98 | 
     99 | # The role above are sufficient for "real robots". The following roles let us
```

## 50. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:4
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
      1 | resource "aws_ecr_repository" "service_scriptbot_image" {
      2 |   count = length(local.services_scripts)
      3 |   name = "${local.services_scripts[count.index].name}_scripts"
>>    4 |   image_tag_mutability = "MUTABLE"
      5 | 
      6 |   provisioner "local-exec" {
      7 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ${local.services_scripts[count.index].name}_scripts"
      8 |   }
      9 | }
     10 | 
```

## 51. `sec_https` — HoussemDellai/terraform-course : `03_Execution_Plan/main.tf`:17
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'https_only'. · `webapp azurerm_app_service`

```hcl
     14 |   }
     15 | }
     16 | 
>>   17 | resource "azurerm_app_service" "webapp" {
     18 |   name                = var.app_service_name
     19 |   location            = azurerm_resource_group.rg.location
     20 |   resource_group_name = azurerm_resource_group.rg.name
     21 |   app_service_plan_id = azurerm_app_service_plan.app_plan.id
     22 | 
     23 |   site_config {
```

## 52. `sec_invalid_bind` — heldersepu/hs-scripts : `TerraForm/win2016/ec2.tf`:27
provedor aws · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_blocks = ["0.0.0.0/0"]`

```hcl
     24 |     from_port   = 0
     25 |     to_port     = 65535
     26 |     protocol    = "tcp"
>>   27 |     cidr_blocks = ["0.0.0.0/0"]
     28 |   }
     29 | }
     30 | 
     31 | resource "aws_instance" "win2016" {
     32 |   ami                    = data.aws_ami.win2016.id
     33 |   instance_type          = "m5.large"
```

## 53. `sec_invalid_bind` — diavbolo/realtime-costs : `networking.tf`:55
provedor aws · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `cidr_block = "0.0.0.0/0"`

```hcl
     52 | resource "aws_route_table" "public_networks" {
     53 |   vpc_id = aws_vpc.main.id
     54 |   route {
>>   55 |     cidr_block = "0.0.0.0/0"
     56 |     gateway_id = aws_internet_gateway.public_network.id
     57 |   }
     58 | }
     59 | 
     60 | resource "aws_route_table_association" "public_network" {
     61 |   route_table_id = aws_route_table.public_networks.id
```

## 54. `sec_hard_pass` — HoussemDellai/terraform-course : `11_vm_win_bastion/main.tf`:55
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded password - Developers should not reveal sensitive information in the source code. (CWE-259) · `admin_password        = "@A…(12)"`

```hcl
     52 |   network_interface_ids = [azurerm_network_interface.vm.id]
     53 |   size                  = "Standard_DS1_v2"
     54 |   admin_username        = "houssem"
>>   55 |   admin_password        = "@A…(12)"
     56 | 
     57 |   os_disk {
     58 |     name                 = "myOsDisk"
     59 |     caching              = "ReadWrite"
     60 |     storage_account_type = "Standard_LRS"
     61 |   }
```

## 55. `sec_hard_secr` — nimbix/jarvice-helm : `terraform/modules/eks/locals.tf`:8
provedor azure · tipo producao

GLITCH: Hard-coded secret - Developers should not reveal sensitive information in the source code. (CWE-798) · `"client_certificate": ""`

```hcl
      5 |         "config_path" = "~/.kube/config-tf.eks.${var.cluster.location["region"]}.${var.cluster.meta["cluster_name"]}",
      6 |         "host" = module.eks.cluster_endpoint,
      7 |         "cluster_ca_certificate" = module.eks.cluster_certificate_authority_data,
>>    8 |         "client_certificate" = "",
      9 |         "client_key" = "",
     10 |         "token" = data.aws_eks_cluster_auth.cluster.token
     11 |     }
     12 |     kube_config_yaml = yamlencode({
     13 |         apiVersion = "v1"
     14 |         kind = "Config"
```

## 56. `sec_https` — HoussemDellai/terraform-course : `02_WebApp/main.tf`:14
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'https_only'. · `app azurerm_linux_web_app`

```hcl
     11 |   sku_name            = "S1"
     12 | }
     13 | 
>>   14 | resource "azurerm_linux_web_app" "app" {
     15 |   name                = var.app_service_name
     16 |   location            = azurerm_resource_group.rg.location
     17 |   resource_group_name = azurerm_resource_group.rg.name
     18 |   service_plan_id     = azurerm_service_plan.plan.id
     19 | 
     20 |   site_config {
```

## 57. `sec_susp_comm` — kvietmeier/Terraform : `azure/AKS/aks-billrun/aksbillrun-network.tf`:35
provedor azure · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# for_each = { for subnet in var.subnets : subnet.name => subnet.address_prefixes }`

```hcl
     32 |   virtual_network_name = azurerm_virtual_network.vnet.name
     33 |   
     34 |   # Create subnets based on number of CIDRs defined in .tfvars
>>   35 |   # for_each = { for subnet in var.subnets : subnet.name => subnet.address_prefixes }
     36 | 
     37 |    for_each = { for each in var.subnets: each.name => each }
     38 |      name             = each.value.name
     39 |      address_prefixes = [each.value.cidr] 
     40 | }
     41 | 
```

## 58. `sec_hard_user` — tetrateio/tetrate-service-bridge-sandbox : `modules/tsb/mp/main.tf`:97
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `db_username: "tsb"`

```hcl
     94 |     es_username = var.es_username
     95 |     es_password = var.es_password
     96 |     # demo db profile
>>   97 |     db_username = "tsb"
     98 |     db_password = "ts…(21)"
     99 |     # demo ldap profile
    100 |     ldap_binddn       = "cn=admin,dc=tetrate,dc=io"
    101 |     ldap_bindpassword = "admin"
    102 |   })]
    103 |   set {
```

## 59. `sec_def_admin` — boxboat/speedboat-terragrunt : `terraform/templates/postgresql/main.tf`:44
provedor azure · tipo exemplo-tutorial

GLITCH: Admin by default - Developers should always try to give the least privileges possible. Admin privileges may indicate a security problem. (CWE-250) · `login = "sqladmin"`

```hcl
     41 | resource "azurerm_postgresql_active_directory_administrator" "this" {
     42 |     server_name = azurerm_postgresql_server.this.name
     43 |     resource_group_name = data.azurerm_resource_group.this.name
>>   44 |     login = "sqladmin"
     45 |     object_id = data.azuread_user.aad_admin.object_id
     46 |     tenant_id = data.azurerm_client_config.current.tenant_id
     47 | }
     48 | 
     49 | resource "azurerm_postgresql_database" "this" {
     50 |     name = "psqldb-${var.scope}"
```

## 60. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/bitbucket/main.tf`:2
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `username = ""`

```hcl
      1 | provider "bitbucket" {
>>    2 |   username = ""
      3 |   password = ""
      4 | }
      5 | 
      6 | locals {
      7 |   owner = ""
      8 | }
```

## 61. `sec_hard_pass` — tetrateio/tetrate-service-bridge-sandbox : `modules/tsb/mp/main.tf`:101
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded password - Developers should not reveal sensitive information in the source code. (CWE-259) · `ldap_bindpassword: "ad…(5)"`

```hcl
     98 |     db_password = "ts…(21)"
     99 |     # demo ldap profile
    100 |     ldap_binddn       = "cn=admin,dc=tetrate,dc=io"
>>  101 |     ldap_bindpassword = "ad…(5)"
    102 |   })]
    103 |   set {
    104 |     name  = "secrets.tsb.cert"
    105 |     value = data.kubernetes_secret.tsb_server_cert.data["tls.crt"]
    106 |   }
    107 |   set {
```

## 62. `sec_hard_secr` — heldersepu/hs-scripts : `TerraForm/efs.tf`:3
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded secret - Developers should not reveal sensitive information in the source code. (CWE-798) · `creation_token   = "aw…(19)"`

```hcl
      1 | resource "aws_efs_file_system" "efs" {
      2 |   count            = var.efs_enabled
>>    3 |   creation_token   = "aw…(19)"
      4 |   performance_mode = "maxIO"
      5 | }
      6 | 
      7 | resource "aws_efs_mount_target" "data" {
      8 |   count          = var.efs_enabled
      9 |   file_system_id = aws_efs_file_system.efs[0].id
```

## 63. `sec_hard_secr` — heldersepu/hs-scripts : `TerraForm/pagerduty/pagerduty.tf`:3
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded secret - Developers should not reveal sensitive information in the source code. (CWE-798) · `token = "6G…(20)"`

```hcl
      1 | # Configure the PagerDuty provider
      2 | provider "pagerduty" {
>>    3 |   token = "6G…(20)"
      4 | }
      5 | 
      6 | # Create a PagerDuty team
      7 | resource "pagerduty_team" "engineering" {
      8 |   name        = "Engineering"
      9 |   description = "All engineering"
```

## 64. `sec_weak_crypt` — jeremyhahn/hashkube : `vault/vault-admin1.tf`:148
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key1}"))}"`

```hcl
    145 |   bucket = "${aws_s3_bucket.vault_bucket_admin1.id}"
    146 |   key    = "${var.vault_pgp_key1}"
    147 |   source = "${path.module}/keys/${var.vault_pgp_key1}"
>>  148 |   etag   = "${md5(file("${path.module}/keys/${var.vault_pgp_key1}"))}"
    149 | }
```

## 65. `sec_susp_comm` — kvietmeier/Terraform : `azure/VMs/linuxvm/linuxvm.main.tf`:141
provedor azure · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# Enable/Disable hyperthreading (requires support ticket to enable feature)`

```hcl
    138 |   }
    139 | 
    140 |   tags = {
>>  141 |     # Enable/Disable hyperthreading (requires support ticket to enable feature)
    142 |     "platformsettings.host_environment.disablehyperthreading" = "false"
    143 |   }
    144 | 
    145 |   /* # Get some info from VM
    146 |   provisioner "remote-exec" {
    147 |     connection {
```

## 66. `sec_invalid_bind` — tetrateio/tetrate-service-bridge-sandbox : `modules/gcp/base/main.tf`:80
provedor azure · tipo exemplo-tutorial

GLITCH: Invalid IP address binding - Binding to the address 0.0.0.0 allows connections from every possible network which might be a security issues. (CWE-284) · `source_ranges = ["0.0.0.0/0"]`

```hcl
     77 |   network = google_compute_network.tsb.self_link
     78 | 
     79 |   direction     = "INGRESS"
>>   80 |   source_ranges = ["0.0.0.0/0"]
     81 | 
     82 |   priority = "1000"
     83 | 
     84 |   allow {
     85 |     protocol = "icmp"
     86 |   }
```

## 67. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:25
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     22 | 
     23 | resource "aws_ecr_repository" "ictf_gamebot" {
     24 |   name = "ictf_gamebot"
>>   25 |   image_tag_mutability = "MUTABLE"
     26 |   # We create the repository only if we didn't pre populate the registry before 
     27 |   count = var.gamebot_registry_repository_url != "" ? 0 : 1
     28 |   
     29 |   provisioner "local-exec" {
     30 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_gamebot" 
     31 |   }
```

## 68. `sec_susp_comm` — ita-social-projects/OoS-Backend : `Terraform/GCP/extralb/cr_lb.tf`:9
provedor gcp · tipo exemplo-tutorial

GLITCH: Suspicious comment - Comments with keywords such as TODO HACK or FIXME may reveal problems possibly exploitable. (CWE-546) · `# TODO: this works if services were already deployed by CD in the build module :(`

```hcl
      6 |   name = "run-static-${var.random_number}"
      7 | }
      8 | 
>>    9 | # TODO: this works if services were already deployed by CD in the build module :(
     10 | data "google_cloud_run_service" "services" {
     11 |   for_each = local.services
     12 |   name     = each.key
     13 |   location = var.region
     14 | }
     15 | 
```

## 69. `sec_https` — HoussemDellai/terraform-course : `05_Web_Sql_database/main.tf`:18
provedor azure · tipo exemplo-tutorial

GLITCH: Suggestion: check for a required attribute with name 'https_only'. · `app azurerm_linux_web_app`

```hcl
     15 |   os_type             = "Linux"
     16 | }
     17 | 
>>   18 | resource "azurerm_linux_web_app" "app" {
     19 |   name                = "mywebapp-01357"
     20 |   resource_group_name = azurerm_resource_group.rg.name
     21 |   location            = azurerm_service_plan.plan.location
     22 |   service_plan_id     = azurerm_service_plan.plan.id
     23 | 
     24 |   site_config {
```

## 70. `sec_def_admin` — boxboat/speedboat-terragrunt : `terraform/templates/postgresql/main.tf`:27
provedor azure · tipo exemplo-tutorial

GLITCH: Admin by default - Developers should always try to give the least privileges possible. Admin privileges may indicate a security problem. (CWE-250) · `administrator_login = "psqladmin"`

```hcl
     24 |     version = var.server_version
     25 |     ssl_enforcement_enabled = true
     26 | 
>>   27 |     administrator_login = "psqladmin"
     28 |     administrator_login_password = random_password.postgres_server.result
     29 | 
     30 |     identity {
     31 |         type = "SystemAssigned"
     32 |     }
     33 | 
```

## 71. `sec_hard_secr` — HoussemDellai/terraform-course : `80_tf_azure_auth/main.tf`:6
provedor azure · tipo exemplo-tutorial

GLITCH: Hard-coded secret - Developers should not reveal sensitive information in the source code. (CWE-798) · `client_secret   = "00…(35)"`

```hcl
      3 | 
      4 |   subscription_id = "00000000000000-4a66-xxxx-4481e2f0517e"
      5 |   client_id       = "00000000000-2860-4349-b20b-da9ad1b9a450"
>>    6 |   client_secret   = "00…(35)"
      7 |   tenant_id       = "00000000000000-4ef3-xxxx-ad55c555e729"
      8 | }
      9 | 
     10 | terraform {
     11 |   required_providers {
     12 |     azurerm = {
```

## 72. `sec_weak_crypt` — heldersepu/hs-scripts : `TerraForm/filemd5/main.tf`:2
provedor aws · tipo exemplo-tutorial

GLITCH: Weak Crypto Algorithm - Weak crypto algorithms should be avoided since they are susceptible to security issues. (CWE-326 | CWE-327) · `value = filemd5("${path.module}/main.tf")`

```hcl
      1 | output "md5" {
>>    2 |   value = filemd5("${path.module}/main.tf")
      3 | }
```

## 73. `sec_hard_user` — heldersepu/hs-scripts : `TerraForm/win2016/ec2.tf`:43
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded user - Developers should not reveal sensitive information in the source code. (CWE-798) · `user     = "Administrator"`

```hcl
     40 | 
     41 |     connection {
     42 |       type     = "winrm"
>>   43 |       user     = "Administrator"
     44 |       password = rsadecrypt(self.password_data, file("~/Downloads/AWS_keys/test.pem"))
     45 |       host     = self.public_dns
     46 |       timeout  = "10m"
     47 |       https    = false
     48 |       insecure = true
     49 |     }
```

## 74. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:69
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     66 | 
     67 | resource "aws_ecr_repository" "ictf_logger" {
     68 |   name = "ictf_logger"
>>   69 |   image_tag_mutability = "MUTABLE"
     70 |   # We create the repository only if we didn't pre populate the registry before 
     71 |   count = var.logger_registry_repository_url != "" ? 0 : 1
     72 |   
     73 |   provisioner "local-exec" {
     74 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_logger" 
     75 |   }
```

## 75. `sec_integrity_policy` — shellphish/ictf-framework : `ares/aws/infrastructure/registry.tf`:13
provedor aws · tipo ctf-inseguro

GLITCH: - · `image_tag_mutability = "MUTABLE"`

```hcl
     10 | 
     11 | resource "aws_ecr_repository" "ictf_database" {
     12 |   name = "ictf_database"
>>   13 |   image_tag_mutability = "MUTABLE"
     14 |   # We create the repository only if we didn't pre populate the registry before 
     15 |   count = var.database_registry_repository_url != "" ? 0 : 1
     16 |   
     17 |   provisioner "local-exec" {
     18 |     command ="python ./populate_docker_registry.py ${var.access_key} ${var.secret_key} ${var.region} ${self.registry_id} ${self.repository_url} ictf_database" 
     19 |   }
```

## 76. `sec_hard_secr` — heldersepu/hs-scripts : `TerraForm/okta/providers.tf`:3
provedor aws · tipo exemplo-tutorial

GLITCH: Hard-coded secret - Developers should not reveal sensitive information in the source code. (CWE-798) · `api_token = ""`

```hcl
      1 | provider "okta" {
      2 |   org_name  = "myorg"
>>    3 |   api_token = ""
      4 |   base_url  = "oktapreview.com"
      5 | }
```
