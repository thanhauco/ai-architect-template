---
doc_id: net-static-ip
title: Reserving a Static IP Address
url: https://docs.acme.cloud/networking/static-ip
source_type: public
---
A static IP address stays the same across restarts and redeployments, which is useful for DNS records and allow-lists.

To reserve a static IP address, open the Networking section of the console, select Reserve IP, choose the region, and attach it to your instance. Reserved static IP addresses incur a small monthly charge while they are not attached to a running instance.

You can keep the same static IP address when migrating a database to a new region by reserving the address first and attaching it after the migration completes.
