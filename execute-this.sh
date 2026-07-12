# Execute this from ansible root directory

git submodule update --init --remote --recursive
chmod -R 0755 .
bash get-tofu-output-from-s3.sh
cd ./inventory && python3 generate_inventory.py && cd ..
ansible-galaxy collection install -r requirements.yaml -p ./collections
ansible-galaxy role install -r requirements.yaml -p ./roles
ansible-playbook playbooks/cluster.yaml
ansible-playbook playbooks/kubectl-helm.yaml
ansible-playbook playbooks/ingress-nginx.yaml
ansible-playbook playbooks/efs-config.yaml
ansible-playbook playbooks/ttf-k8s.yaml
