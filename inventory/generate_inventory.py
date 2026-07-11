import os
import json
import yaml
import configparser

config = configparser.ConfigParser()
config.read('../ansible.cfg')

home = os.environ.get("HOME")

with open(f'{home}/ttfek-config.json', 'r') as tc_file:
    tc_config = json.load(tc_file)

with open('vars.yaml', 'w', newline='\n') as v_file:
    yaml.dump(tc_config, v_file, default_flow_style=False)

config['defaults']['private_key_file'] = tc_config['private_key_file_path']
config['defaults']['remote_user'] = tc_config['user']

with open('../ansible.cfg', 'w', newline='\n') as ac_file:
    config.write(ac_file)



with open(f'{home}/ttfek-tofu-output.json', 'r') as t_file:
    tofu_output = json.load(t_file)

with open('hosts.template.yaml', 'r') as ht_file:
    hosts = yaml.safe_load(ht_file)


nodes_info = tofu_output['nodes_info']['value']
bastion_info = tofu_output['node_bastion_info']['value']

hosts['kubernetes_masters']['hosts'] = {}
hosts['kubernetes_workers']['hosts'] = {}

hosts['kubernetes_masters']['vars']['ansible_user'] = tc_config['user']
hosts['kubernetes_workers']['vars']['ansible_user'] = tc_config['user']
hosts['kubernetes']['vars']['ansible_user'] = tc_config['user']
hosts['bastion']['vars']['ansible_user'] = tc_config['user']

for idx, node in enumerate(nodes_info):
    if idx == 0:
        hosts['kubernetes_masters']['vars']['kubernetes_role'] = "control_plane"
        hosts['kubernetes_masters']['hosts'][f"node_{idx}"] = {}
        hosts['kubernetes_masters']['hosts'][f"node_{idx}"]['ansible_host'] = node['node_ip']
    else:
        hosts['kubernetes_workers']['vars']['kubernetes_role'] = "node"
        hosts['kubernetes_workers']['hosts'][f"node_{idx}"] = {}
        hosts['kubernetes_workers']['hosts'][f"node_{idx}"]['ansible_host'] = node['node_ip']

hosts['bastion']['hosts']['bastion_node'] = {}
hosts['bastion']['hosts']['bastion_node']['ansible_host'] = bastion_info['private_ip']

yaml.SafeDumper.add_representer(
    type(None),
    lambda dumper, value: dumper.represent_scalar('tag:yaml.org,2002:null', '')
)

with open('hosts.yaml', 'w', newline='\n') as h_file:
    yaml.safe_dump(hosts, h_file, default_flow_style = False)
