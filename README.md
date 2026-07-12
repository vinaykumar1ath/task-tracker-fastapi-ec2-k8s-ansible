# A ansible configuration directory configuring a ec2 instances in a VPC into a Kubernetes cluster

Generates dynamic ansible host inventory using terraform output files and configuration files. So, it requires two files as configuration input, `ttfek-tofu-output.json` and `ttfek-config.json`.

ttfek-config.json is supplied to the bastion node from the terraform run itself through ssh, and ttfek-tofu-output.json from s3, uploaded by after terraform outputs

Needs template files for the hosts and ansible configuration, it takes that from `ansible.cfg` and `inventory/hosts.template.yaml`.

## Using this to spawn Kubernetes cluster

Python script at `./inventory/generate_inventory.py` does the preparation job, it takes input from the configuration files and template files and renders it into a working ansible workspace. what it does:
 - takes tofu outputs, it has the 'bastion' node (the ansible execution host) and regular nodes (Kubernetes cluster hosts)'s ip addresses and network information.
 - takes ttfek config (tofu outputs and some configurations boiled down into one single configuration), and supplies outputs to yaml files and inventory generator.

configuration variables are:
1. `kubernetes_version` => Kubernetes version of the cluster
2. `kubectl_version` => kubectl version specifically on bastion node
3. `helm_version` => helm version specifically on bastion node
4. `efs_dns` => efs mount point dns in this vpc for ec2 instances to access
5. `user => username` on the ansible configs and for ssh access
6. `private_key_file_path` => location of ssh private key file on bastion node
7. `nodeport_ingress_http` => http ingress port on ec2 instances for the Load balancer target group
8. `nodeport_ingress_https` => https ingress port as the above port
9. `efs_storage` => efs configuration size (not used in the present configuration)
10. `efs_path` => path on the efs server where the volume is mounted to MySQL pods on Kubernetes cluster


### The 'execute-this.sh' script pieces all together and makes into abstract steps

1. Clone this repository on bastion node.
2. Clone the submodule that has the application Kubernetes configuration.
3. Get `ttfek-tofu-output.json` file from the s3.
4. Generate working inventory from `inventory/generate_inventory.py`
5. Download collections and roles required from `requirements.yaml`.
6. Create the cluster using `playbooks/cluster.yaml`.
7. Configure bastion node for cluster access and helm from `playbooks/kubectl-helm.yaml`.
8. Download ingress-nginx helm package from helm repository from `playbooks/ingress-nginx.yaml`.
9. Configure efs as volume to mount to MySQL pods using `playbooks/efs-config.yaml`.
10. Deploy the task-tracker-fastapi-k8s application on the cluster using `tt-k8s.yaml`.
