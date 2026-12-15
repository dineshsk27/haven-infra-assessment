## before
~~~text
$ kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-7ddc7d7875-2k7sc
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.2
Start Time:       Tue, 15 Dec 2026 19:45:29 +0000
Labels:           app=photo-api
                  pod-template-hash=7ddc7d7875
Annotations:      <none>
Status:           Running
IP:               10.244.0.5
IPs:
  IP:           10.244.0.5
Controlled By:  ReplicaSet/photo-api-7ddc7d7875
Containers:
  photo-api:
    Container ID:   containerd://c9553597fb8c7d606241fcbe155d50c12a6d316a2d2a8898e1bde0eb9da80a8c
    Image:          haven/photo-api:dev
    Image ID:       sha256:6da13fb05dd975f25bbab515fcc5bc41efe24b0cb0605ef4191e313e7937b422
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Tue, 15 Dec 2026 19:45:30 +0000
    Ready:          False
    Restart Count:  0
    Liveness:       http-get http://:8080/health delay=5s timeout=1s period=5s #success=1 #failure=3
    Readiness:      http-get http://:8080/health delay=0s timeout=1s period=5s #success=1 #failure=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-fr46g (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       False 
  ContainersReady             False 
  PodScheduled                True 
Volumes:
  kube-api-access-fr46g:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age               From               Message
  ----     ------     ----              ----               -------
  Normal   Scheduled  22s               default-scheduler  Successfully assigned haven/photo-api-7ddc7d7875-2k7sc to haven-control-plane
  Normal   Pulled     21s               kubelet            Container image "haven/photo-api:dev" already present on machine
  Normal   Created    21s               kubelet            Created container: photo-api
  Normal   Started    21s               kubelet            Started container photo-api
  Warning  Unhealthy  21s               kubelet            Readiness probe failed: Get "http://10.244.0.5:8080/health": dial tcp 10.244.0.5:8080: connect: connection refused
  Warning  Unhealthy  6s (x3 over 16s)  kubelet            Liveness probe failed: HTTP probe failed with statuscode: 404
  Normal   Killing    6s                kubelet            Container photo-api failed liveness probe, will be restarted
  Warning  Unhealthy  1s (x5 over 20s)  kubelet            Readiness probe failed: HTTP probe failed with statuscode: 404
~~~
## after
~~~text
$ kubectl -n haven describe pod -l app=photo-api
Name:             photo-api-67b66b66b-pqpkq
Namespace:        haven
Priority:         0
Service Account:  photo-api
Node:             haven-control-plane/172.18.0.2
Start Time:       Tue, 15 Dec 2026 19:46:03 +0000
Labels:           app=photo-api
                  pod-template-hash=67b66b66b
Annotations:      <none>
Status:           Running
IP:               10.244.0.6
IPs:
  IP:           10.244.0.6
Controlled By:  ReplicaSet/photo-api-67b66b66b
Containers:
  photo-api:
    Container ID:   containerd://64b7c98d28790005a581de61bf920f4be0248ceed534e2fc033ca8c0300bc410
    Image:          haven/photo-api:dev
    Image ID:       sha256:6da13fb05dd975f25bbab515fcc5bc41efe24b0cb0605ef4191e313e7937b422
    Port:           8080/TCP
    Host Port:      0/TCP
    State:          Running
      Started:      Tue, 15 Dec 2026 19:46:03 +0000
    Ready:          True
    Restart Count:  0
    Liveness:       http-get http://:8080/healthz delay=5s timeout=1s period=5s #success=1 #failure=3
    Readiness:      http-get http://:8080/ready delay=0s timeout=1s period=5s #success=1 #failure=3
    Environment:    <none>
    Mounts:
      /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-2lb7c (ro)
Conditions:
  Type                        Status
  PodReadyToStartContainers   True 
  Initialized                 True 
  Ready                       True 
  ContainersReady             True 
  PodScheduled                True 
Volumes:
  kube-api-access-2lb7c:
    Type:                    Projected (a volume that contains injected data from multiple sources)
    TokenExpirationSeconds:  3607
    ConfigMapName:           kube-root-ca.crt
    Optional:                false
    DownwardAPI:             true
QoS Class:                   BestEffort
Node-Selectors:              <none>
Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
                             node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
Events:
  Type     Reason     Age   From               Message
  ----     ------     ----  ----               -------
  Normal   Scheduled  44s   default-scheduler  Successfully assigned haven/photo-api-67b66b66b-pqpkq to haven-control-plane
  Normal   Pulled     44s   kubelet            Container image "haven/photo-api:dev" already present on machine
  Normal   Created    44s   kubelet            Created container: photo-api
  Normal   Started    44s   kubelet            Started container photo-api
  Warning  Unhealthy  44s   kubelet            Readiness probe failed: Get "http://10.244.0.6:8080/ready": dial tcp 10.244.0.6:8080: connect: connection refused
~~~

## Service response
~~~json
{"service": "photo-api", "config": {"max_upload_mb": "25", "region": "us-east-1"}}
~~~
