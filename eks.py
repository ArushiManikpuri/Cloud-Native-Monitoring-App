from kubernetes import client, config
#load kubernetes config
config.load_kube_config()

#Create kubernetes api clients
apps_v1 = client.AppsV1Api() #For creating deployments
core_v1 = client.CoreV1Api() #For creating services

# Define the deployment
deployment = client.V1Deployment(
    metadata=client.V1ObjectMeta(name="my-flask-app"),
    spec=client.V1DeploymentSpec(
        replicas=1,
        selector=client.V1LabelSelector(
            match_labels={"app": "my-flask-app"}
        ),
        template=client.V1PodTemplateSpec(
            metadata=client.V1ObjectMeta(
                labels={"app": "my-flask-app"}
            ),
            spec=client.V1PodSpec(
                containers=[
                    client.V1Container(
                        name="my-flask-container",
                        image="173300940412.dkr.ecr.us-east-1.amazonaws.com/my-cloud-native-repo:latest-small",
                        ports=[client.V1ContainerPort(container_port=5000)]
                    )
                ]
            )
        )
    )
)

#Create the deployment
api_response = apps_v1.create_namespaced_deployment(
    body=deployment,
    namespace="default"
)

print(f"Deployment created: {api_response.metadata.name}")

#Create a service to expose the deployment
service = client.V1Service(
    metadata=client.V1ObjectMeta(name="my-flask-service"),
    spec=client.V1ServiceSpec(
        selector={"app": "my-flask-app"},
        ports=[client.V1ServicePort(port=80, target_port=5000)],
        type="LoadBalancer"
    )
)

#Create the service
service_response = core_v1.create_namespaced_service(
    body=service,
    namespace="default"
)

print(f"Service created: {service_response.metadata.name}")
