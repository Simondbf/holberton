Project: Intro to Containers (Docker Concepts)
https://intranet.hbtn.io/projects/3694

## **Introduction**

Modern software development requires environments that are predictable, reproducible, and easy to share. As applications become more complex, configuring systems manually leads to inconsistencies, hidden dependencies, and difficult-to-reproduce errors.

Containers address these problems by packaging an application together with its runtime environment in a lightweight, isolated unit. Instead of depending on how a machine is configured, containers provide a consistent execution context that behaves the same way across different systems.

This project introduces the foundational concepts of containerization using Docker. The emphasis is on understanding how containers work, what problems they solve, and how their behavior differs from traditional execution environments.

---

## **Context**

Containers define a specific way of running software:

* Applications execute inside isolated environments.
* Filesystems are composed of immutable layers with a temporary writable layer.
* Processes have a defined lifecycle that starts and ends explicitly.
* Data persistence must be configured intentionally.

This project explores these characteristics through observation and reasoning. By interacting directly with containers, inspecting their structure, and modifying their behavior, you will develop a mental model of how containerized systems operate and why they are widely used in modern development workflows.

---

## **Learning Objectives**

By completing this project, you will be able to:

* Explain the differences between physical machines, virtual machines, and containers.
* Describe the problems containers are designed to solve.
* Install Docker and verify that the container runtime is functioning.
* Pull images from a container registry and run basic containers.
* Inspect containers and images to understand configuration, metadata, and runtime information.
* Understand the purpose and structure of a Dockerfile.
* Build custom images and reason about image layers.
* Explain how Docker reuses or rebuilds layers during image builds.
* Describe how containers move through different lifecycle states.
* Distinguish between ephemeral container storage and persistent volumes.
* Manage disk usage by removing unused Docker resources.

These objectives focus on understanding behavior, causality, and system design rather than memorizing commands.

---

## **Resources**

The following resources are recommended for research and reference:

### **Official Documentation**

* Docker Overview:
  [https://docs.docker.com/get-started/overview/](https://docs.docker.com/get-started/overview/)
* Docker Installation Guide:
  [https://docs.docker.com/get-docker/](https://docs.docker.com/get-docker/)
* Docker Command-Line Reference:
  [https://docs.docker.com/engine/reference/commandline/docker/](https://docs.docker.com/engine/reference/commandline/docker/)
* Dockerfile Reference:
  [https://docs.docker.com/engine/reference/builder/](https://docs.docker.com/engine/reference/builder/)

### **Storage and Persistence**

* Docker Storage Overview:
  [https://docs.docker.com/storage/](https://docs.docker.com/storage/)
* Docker Volumes Documentation:
  [https://docs.docker.com/storage/volumes/](https://docs.docker.com/storage/volumes/)

### **Images and Layers**

* Images, Containers, and Storage Drivers:
  [https://docs.docker.com/storage/storagedriver/](https://docs.docker.com/storage/storagedriver/)

### **Supplementary Reading**

* Containers vs. Virtual Machines (conceptual comparison):
  [https://www.redhat.com/en/topics/containers/containers-vs-vms](https://www.redhat.com/en/topics/containers/containers-vs-vms)

You are expected to use these resources to **investigate, verify, and reason** about container behavior rather than relying on surface-level explanations.

    Tasks

        Report an issue

            ×
            Report an issue

            Your message is sent to the academic team. Please be specific so we can fix it quickly.

              Related task (optional)

                Not specific to one task
                  Computing Environment
                  Identifying Development Challenges
                  Preparing the Local Environment
                  Pulling and Running a Basic Container
                  Inspecting Images and Containers
                  Creating a Custom Dockerfile
                  Observing Docker Build Cache Behavior
                  Understanding the Container Lifecycle
                  Volumes and Persistence Basics
                  Cleaning Up the Docker System State

              What kind of problem is it?

                Choose a category…
                  Problem with resources / links
                  Problem with content / instructions
                  Problem with the checker
                  Other

              Describe the issue

            Cancel
            Send report

      0. Computing Environment

    ### **Introduction**

Physical machines, virtual machines, and containers differ in how they use hardware, manage isolation, and run workloads. Understanding these differences is essential for anyone working with modern infrastructure. This activity requires interpreting a set of characteristics and determining which environment each one describes.

By analyzing instead of memorizing, you strengthen your ability to reason about system behavior — a skill that becomes increasingly important when you begin working with real containerized workflows.

---

### Objective

Map a set of characteristic to the environment where that applies.

Environments:

* Physical Machine
* Virtual Machine
* Container

      Score of the task

              0.6

            /1

              pt

              60.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Incorrect

                      Map each characteristic to the environment that applies.

                        My answers:

                                  Uses hardware resources directly without intermediary layers

                                  Includes a full guest operating system

                                  Shares the host kernel with other isolated environments

                                  Depends on a hypervisor to run workloads

                                  Provides process-level isolation with minimal overhead

                                  Physical Machine

                                  Virtual Machine

                                  Container

                                  Virtual Machine

                                  Container

                          Correct matches:

                                      Uses hardware resources directly without intermediary layers

                                      Includes a full guest operating system

                                      Shares the host kernel with other isolated environments

                                      Depends on a hypervisor to run workloads

                                      Provides process-level isolation with minimal overhead

                                      Physical Machine

                                      Virtual Machine

                                      Container

                                      Virtual Machine

                                      Container

                        Question 2:
                          (1 point)

                          Incorrect

                      Map each characteristic to the environment that applies.

                        My answers:

                                  Has the highest resource consumption for a single workload

                                  Can be created or destroyed almost instantly

                                  Requires booting an entire OS image before applications run

                                  Provides the strongest isolation boundary

                                  Stores application dependencies inside a layered image filesystem

                                  Virtual Machine

                                  Container

                                  Virtual Machine

                                  Virtual Machine

                                  Container

                          Correct matches:

                                      Has the highest resource consumption for a single workload

                                      Can be created or destroyed almost instantly

                                      Requires booting an entire OS image before applications run

                                      Provides the strongest isolation boundary

                                      Stores application dependencies inside a layered image filesystem

                                      Virtual Machine

                                      Container

                                      Virtual Machine

                                      Virtual Machine

                                      Container

                        Question 3:
                          (1 point)

                          Incorrect

                      Map each characteristic to the environment that applies.

                        My answers:

                                  Achieves isolation through hardware abstraction

                                  Often used when hardware-level control or performance is required

                                  Typically used to package applications with runtime dependencies

                                  Requires significantly more disk space than the other environments

                                  Cannot run without a host operating system

                                  Virtual Machine

                                  Physical Machine

                                  Container

                                  Virtual Machine

                                  Container

                          Correct matches:

                                      Achieves isolation through hardware abstraction

                                      Often used when hardware-level control or performance is required

                                      Typically used to package applications with runtime dependencies

                                      Requires significantly more disk space than the other environments

                                      Cannot run without a host operating system

                                      Virtual Machine

                                      Physical Machine

                                      Container

                                      Virtual Machine

                                      Container

        ×
        Students who are done with "0. Computing Environment"

      1. Identifying Development Challenges

    ### **Introduction**

Containers did not become popular simply because they are lightweight. They solve specific and recurring problems developers face when working across different machines, operating systems, and dependency sets. To understand why containers matter, you must be able to recognize these problems when you see them and understand which container feature addresses them.

This activity requires analyzing multiple development-related situations and identifying the primary benefit of containers demonstrated by each one. Instead of writing explanations, you will classify each scenario according to which container advantage it represents.

This builds the foundation for evaluating when containerization is appropriate and when it is unnecessary, a key competency for any modern software engineer.

---

### **Objective**

Link each scenario to the container capability that solves or mitigates the situation.
You must reason about the underlying problem (e.g., environment drift, reproducibility, isolation, portability).

**Capabilities:**

* `CONSISTENCY` → Ensuring identical environments across machines
* `ISOLATION` → Preventing dependencies from interfering with each other or the host
* `PORTABILITY` → Running the same packaged application on any supported system
* `REPRODUCIBILITY` → Guaranteeing deterministic builds and executions
* `LIGHTWEIGHT` → Achieving fast start-up and low-overhead execution

---

#### **Instructions**

1. Review official documentation and reliable sources describing core container advantages.
2. Understand what each concept means in practice.
3. Choose the correct classification code for each scenario based on container behavior and purpose.
4. Each scenario corresponds to one of the five container benefits listed above.

      Score of the task

              0.8

            /1

              pt

              80.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Correct

                      1. Review official documentation and reliable sources describing core container advantages.
2. Understand what each concept means in practice.
3. Choose the correct classification code for each scenario based on container behavior and purpose.

                        My answers:

                                  An application works on one developer’s machine but fails on another due to mismatched library versions.

                                  Two projects require different versions of the same programming language and conflict when installed on the host.

                                  A team wants to guarantee that every build produces identical binary artifacts, regardless of who executes it.

                                  A company needs to run the same application across Linux, macOS, and Windows hosts without modifying the application.

                                  A test suite needs to start hundreds of ephemeral environments quickly to run isolated workloads.

                                  CONSISTENCY

                                  ISOLATION

                                  REPRODUCIBILITY

                                  PORTABILITY

                                  LIGHTWEIGHT

                        Question 2:
                          (1 point)

                          Incorrect

                        My answers:

                                  A scientific workflow requires guaranteeing that all dependencies remain identical over time, even years later.

                                  Running a full virtual machine for one small script consumes too many resources.

                                  A data-processing job is packaged once and executed unchanged on cloud servers and local machines.

                                  A development environment must be recreated reliably after onboarding new team members.

                                  Multiple microservices run on the same host but must not access each other’s files or processes.

                                  REPRODUCIBILITY

                                  LIGHTWEIGHT

                                  PORTABILITY

                                  CONSISTENCY

                                  ISOLATION

                          Correct matches:

                                      A scientific workflow requires guaranteeing that all dependencies remain identical over time, even years later.

                                      Running a full virtual machine for one small script consumes too many resources.

                                      A data-processing job is packaged once and executed unchanged on cloud servers and local machines.

                                      A development environment must be recreated reliably after onboarding new team members.

                                      Multiple microservices run on the same host but must not access each other’s files or processes.

                                      REPRODUCIBILITY

                                      LIGHTWEIGHT

                                      PORTABILITY

                                      CONSISTENCY

                                      ISOLATION

        ×
        Students who are done with "1. Identifying Development Challenges"

      2. Preparing the Local Environment

    ### **Introduction**

Before any meaningful interaction with containers, a functioning Docker runtime must be installed locally. Docker Desktop provides the Docker Engine, system tray controls, and the command-line interface required to pull images, run containers, and inspect container states.

A correct installation ensures that the environment behaves consistently with course expectations. This activity focuses on verifying that the installation works and that the Docker CLI responds correctly. Understanding how to validate your own environment is an essential real-world skill: developers frequently need to confirm whether the issue is their code or a misconfigured runtime.

---

### **Objective**

Install Docker Desktop and verify that both the application and the command-line interface operate correctly.

---

### **Instructions**

1. Download Docker Desktop for your operating system using the official documentation:

   * [https://docs.docker.com/get-docker/](https://docs.docker.com/get-docker/)

2. Complete the installation according to your platform’s requirements.
   Ensure that Docker Desktop launches successfully and shows that the Docker Engine is running (e.g., the status indicator is green or shows “Running”).

3. Open a terminal or command prompt and execute the following diagnostic command:

   ```
   docker --version
   ```

   This must return the version of the Docker client installed.
   An example of valid output (your version may differ):

   ```
   Docker version 26.0.1, build f46102e
   ```

4. Next, verify that the Docker Engine is active by running:

   ```
   docker info
   ```

   This command contacts the engine and prints configuration and system details.
   A small excerpt of expected output (your values will differ):

   ```
   Client:
    Version:           26.0.1
   ...

   Server:
    Containers:        0
    Images:            0
    Storage Driver:    overlay2
   ```

   Seeing a **Server** section confirms that the Docker daemon is reachable.

5. Finally, test that Docker can run a container by executing:

   ```
   docker run hello-world
   ```

   If the installation is correct, you should see a message similar to:

   ```
   Hello from Docker!
   This message shows that your installation appears to be working correctly.
   ```

   The image will be downloaded automatically if it is not already present.

6. No files need to be created for this activity.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The docker --version command succeeds.

                  The docker info command returns server details, demonstrating that the engine is active.

                  The docker run hello-world command prints the confirmation message.

        ×
        Students who are done with "2. Preparing the Local Environment"

      3. Pulling and Running a Basic Container

    ### **Introduction**

Running a container for the first time is a key milestone in learning how containerized environments work. Unlike traditional applications, containers bundle their own isolated environment and execute consistently across systems. Pulling an image retrieves a ready-to-run packaged filesystem and metadata, while running the container launches a process inside that isolated environment.

This activity focuses on verifying that your Docker installation can pull images from a registry and run them successfully. These two abilities—retrieving images and executing them—are the foundation for virtually every container workflow in real development environments.

---

### **Objective**

Confirm that your local Docker installation can download images and execute containers using standard official images.

---

### **Instructions**

1. Open a terminal or command prompt where Docker is available.

2. Pull the official **hello-world** image from Docker Hub:

   ```
   docker pull hello-world
   ```

   A correct execution prints messages describing the steps completed.
   An example of valid output (your digest and layers may differ):

   ```
   Using default tag: latest
   latest: Pulling from library/hello-world
   Digest: sha256:...
   Status: Downloaded newer image for hello-world:latest
   ```

3. Run the container based on this image:

   ```
   docker run hello-world
   ```

   When executed successfully, the container prints a friendly confirmation message and exits.
   You should see something similar to:

   ```
   Hello from Docker!
   This message shows that your installation appears to be working correctly.
   ```

4. Pull a second lightweight image, **alpine**, which will be used throughout later activities:

   ```
   docker pull alpine
   ```

   Expected output includes lines indicating that one or more layers were downloaded.

5. Start an interactive shell inside a new container created from the `alpine` image:

   ```
   docker run -it alpine sh
   ```

   Once inside the container, confirm you are running in an isolated environment by executing:

   ```
   uname -a
   ```

   and

   ```
   ls /
   ```

   These commands should reveal a minimal filesystem with a different root directory from your host.

6. Exit the container by typing:

   ```
   exit
   ```

7. No files need to be created or submitted.

      Score of the task

              1

            /1

              pt

              100.0%

               0 correction requests

        Self Validation

                  The hello-world container runs and prints the expected confirmation message.

                  The alpine image is pulled without errors.

                  An interactive shell inside an Alpine container works and responds to commands.

        ×
        Students who are done with "3. Pulling and Running a Basic Container"

      4. Inspecting Images and Containers

    ## **Introduction**

Images and containers form the foundation of Docker’s execution model. Images define *what* a container will look like; containers represent a running instance with its own state and lifecycle. Inspecting them reveals how Docker structures data, tracks configuration, handles filesystem changes, and reports real-time behavior.

By exploring these inspection commands, you begin to understand Docker beyond surface-level usage. The conceptual classification that follows reinforces how image layers, container layers, metadata, and runtime information differ.

---

### **Practical Exploration**

The following actions help you build intuition about how Docker exposes information. Each command explanation clarifies what it does and why it matters.

---

#### **Listing images**

```
docker images
```

**Purpose:** Displays all locally stored images.
Shows repository, tag, image ID, size, and creation date.

---

#### **Listing running containers**

```
docker ps
```

**Purpose:** Lists only containers that are currently executing.
Indicates status, runtime command, container name, and more.

---

#### **Listing all containers, including stopped ones**

```
docker ps -a
```

**Purpose:** Lists *all* containers, regardless of state.
**Parameter:** `-a` (all) includes exited containers.

---

#### **Creating a container for inspection**

```
docker run -it --name inspect-demo alpine sh
```

**Purpose:** Launches a new container and starts an interactive shell in it.
**Parameters:**

* `-i` → keeps STDIN open
* `-t` → allocates a pseudo-terminal
* `--name inspect-demo` → assigns a readable name
* `alpine` → base image
* `sh` → shell executed inside the container

Inside the container:

```
echo "test" > /tmp/example.txt
```

Creates a file inside the container’s writable layer.

```
ls /tmp
```

Shows that the file exists in the container filesystem.

Exit the container:

```
exit
```

---

### **Inspecting container metadata**

```
docker inspect inspect-demo
```

**Purpose:** Shows detailed JSON metadata.
Includes environment variables, config, mounts, networking, and other persistent properties.

---

### **Viewing container logs**

```
docker logs inspect-demo
```

**Purpose:** Prints the container’s STDOUT/STDERR history.
Useful when applications inside containers produce output or errors.

---

### **Viewing live resource usage**

```
docker stats
```

**Purpose:** Displays real-time CPU, memory, network, and I/O usage of running containers.
Displayed values change continuously as the container runs.

      Score of the task

              2.25

            /3

              pts

              75.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Correct

                      ### Clasification Codes:

* `IMAGE_LAYER` → immutable filesystem layers belonging to an image
* `CONTAINER_LAYER` → writable layer unique to a container
* `METADATA` → stored configuration and descriptive properties
* `RUNTIME_INFO` → dynamic data that changes while a container runs

                        My answers:

                                  Represents a filesystem layer that never changes after creation.

                                  Stores modifications written by processes inside the running container.

                                  Includes configuration such as environment variables, network settings, and entrypoint details.

                                  Shows CPU, memory, and I/O activity while the container is running.

                                  IMAGE_LAYER

                                  CONTAINER_LAYER

                                  METADATA

                                  RUNTIME_INFO

                        Question 2:
                          (1 point)

                          Incorrect

                      ### Clasification Codes:

* `IMAGE_LAYER` → immutable filesystem layers belonging to an image
* `CONTAINER_LAYER` → writable layer unique to a container
* `METADATA` → stored configuration and descriptive properties
* `RUNTIME_INFO` → dynamic data that changes while a container runs

                        My answers:

                                  Forms part of the stack of layers used to generate new containers.

                                  Is removed when the container is deleted unless persisted via a mounted volume.

                                  Appears inside the JSON produced by inspection commands.

                                  Changes continuously based on what the container’s process is doing.

                                  IMAGE_LAYER

                                  CONTAINER_LAYER

                                  METADATA

                                  RUNTIME_INFO

                          Correct matches:

                                      Forms part of the stack of layers used to generate new containers.

                                      Is removed when the container is deleted unless persisted via a mounted volume.

                                      Appears inside the JSON produced by inspection commands.

                                      Changes continuously based on what the container’s process is doing.

                                      IMAGE_LAYER

                                      CONTAINER_LAYER

                                      METADATA

                                      RUNTIME_INFO

        ×
        Students who are done with "4. Inspecting Images and Containers"

      5. Creating a Custom Dockerfile

    ### **Introduction**

A Dockerfile describes how an image is built. It defines the base environment, the files added, the commands executed to configure the image, and the default behavior when a container starts. Understanding Dockerfile instructions is essential because images define the foundation for all containerized applications.
This activity introduces the core structure of a Dockerfile and how it defines layered, reproducible environments.

The practical part guides you through writing a simple Dockerfile and building an image from it. The conceptual classification ensures you understand what each common instruction does.

---

### **Practical Exploration**

The following actions familiarize you with the mechanics of creating, building, and running a custom image.
They do not produce files for validation but must be performed to understand the conceptual portion.

---

#### **Creating the project directory**

Create a directory named:

```
dockerfile_project
```

Enter it:

```
cd dockerfile_project
```

**Purpose:** Keeps the Dockerfile and related files isolated in a clean workspace.

---

#### **Creating a file to include in the image**

Create a small text file:

```
echo "Hello from inside the image" > message.txt
```

**Purpose:** This file will be embedded into the image using a Dockerfile instruction.
`echo` writes the string into a file named `message.txt`.

---

#### **Writing the Dockerfile**

Create a file named:

```
Dockerfile
```

Inside it, you must include:

* A `FROM` instruction defining the base image (`alpine`).
  **Purpose:** Specifies the starting filesystem and environment.
* A `COPY` instruction adding `message.txt` into the image.
  **Purpose:** Places files into the filesystem of the image.
* A `RUN` instruction installing at least one package.
  Example packages: `curl` for Alpine (`apk add curl`), or `requests` if using Python + pip.
  **Purpose:** Executes build-time commands to modify the image.
* A `CMD` instruction defining the default command executed when a container starts.
  Example:

  ```
  CMD ["cat", "/message.txt"]
  ```

This produces a minimal but functional image demonstrating the core Dockerfile lifecycle.

---

#### **Building the image**

From inside `dockerfile_project`, build the custom image:

```
docker build -t mycustomimage .
```

**Purpose:**

* `docker build` constructs an image from a Dockerfile.
* `-t mycustomimage` assigns a tag (a human-readable name).
* `.` tells Docker to use the current directory as the build context.

When successful, the output will show build steps corresponding to each instruction in the Dockerfile.

---

#### **Running the image**

Execute the custom image:

```
docker run mycustomimage
```

**Purpose:** Creates a container from the newly built image and runs the default command defined with `CMD`.

You should see the message printed from inside the image.

      Score of the task

              2.25

            /3

              pts

              75.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Incorrect

                      ### Clasification Codes:

* `BASE_IMAGE` → describes how an image inherits from an existing environment
* `FILE_ADDITION` → refers to adding or copying files into an image
* `BUILD_COMMAND` → describes commands executed *during* the image build
* `RUNTIME_COMMAND` → describes behavior at *container startup*, not build time

                        My answers:

                                  Defines the initial filesystem and environment used to build the image.

                                  Places a file from the build context into the image’s filesystem.

                                  Executes a command that modifies the image at build time.

                                  Specifies the default program that runs when a container starts.

                                  BASE_IMAGE

                                  FILE_ADDITION

                                  BUILD_COMMAND

                                  RUNTIME_COMMAND

                          Correct matches:

                                      Defines the initial filesystem and environment used to build the image.

                                      Places a file from the build context into the image’s filesystem.

                                      Executes a command that modifies the image at build time.

                                      Specifies the default program that runs when a container starts.

                                      BASE_IMAGE

                                      FILE_ADDITION

                                      BUILD_COMMAND

                                      RUNTIME_COMMAND

                        Question 2:
                          (1 point)

                          Correct

                        My answers:

                                  Determines the parent image from which layers are inherited.

                                  Adds application code, configuration, or other assets into the image.

                                  Installs additional packages or dependencies inside the image.

                                  Runs only when a container created from the image is executed.

                                  BASE_IMAGE

                                  FILE_ADDITION

                                  BUILD_COMMAND

                                  RUNTIME_COMMAND

        ×
        Students who are done with "5. Creating a Custom Dockerfile"

      6. Observing Docker Build Cache Behavior

    ### **Introduction**

Docker images are built in layers. Each Dockerfile instruction typically creates a new layer, and Docker can reuse layers from previous builds when the instruction and its context have not changed. This *build cache* makes rebuilds much faster, especially when only a small part of the Dockerfile changes.

Understanding how this cache behaves is crucial for efficient image design. Poorly structured Dockerfiles rebuild unnecessarily and slow down feedback loops. Well-structured ones take advantage of caching so that only the truly changed parts rebuild.

This activity combines a practical build/rebuild exercise with a conceptual classification of how caching works.

---

### Practical Exploration

The practical goal is to:

* Build your existing custom image.
* Run it to confirm it works.
* Modify one line in the Dockerfile.
* Rebuild and observe which layers are reused and which are rebuilt.

No files are produced for evaluation here, but performing these actions is necessary to understand the conceptual part.

---

#### Using the previous Dockerfile

Use the same directory created in the previous activity (for example, `dockerfile_project`) containing:

* A `Dockerfile` based on `alpine` or `python`.
* A `message.txt` file copied into the image.
* At least one `RUN` instruction installing a package.
* A `CMD` instruction that prints the message or runs a simple program.

If that directory does not exist anymore, recreate it with the same structure before continuing.

---

#### Building the initial image

From inside the project directory, build an image with a clear tag:

```bash
docker build -t mycustomimage:v1 .
```

**Purpose:**

* `docker build` creates an image from the Dockerfile and build context.
* `-t mycustomimage:v1` assigns the tag `mycustomimage:v1` to the resulting image.
* `.` tells Docker to use the current directory as the build context.

During the build, pay attention to lines such as `Using cache` or `Running in ...`, as they indicate whether Docker is reusing a cached layer or executing the instruction again.

---

#### Running the image

Run the image to confirm it behaves as expected:

```bash
docker run mycustomimage:v1
```

**Purpose:**

* `docker run` creates a container from `mycustomimage:v1` and runs the default command defined in `CMD`.

You should see the expected output (for example, the content of `message.txt`).

---

#### Modifying the Dockerfile

Choose **one single Dockerfile instruction** to change in a meaningful way. For example:

* Modify the `RUN` instruction that installs packages by adding an extra package.
  Example (Alpine):

  ```Dockerfile
  RUN apk add --no-cache curl
  ```

  changed to:

  ```Dockerfile
  RUN apk add --no-cache curl wget
  ```

or

* Change the `CMD` instruction to print an additional line or run a slightly different command.

The change must be significant enough that Docker treats that instruction as different from the previous build.

---

#### Rebuilding with a new tag

Rebuild the image with a **new tag**:

```bash
docker build -t mycustomimage:v2 .
```

**Purpose:**

* Reuses existing cached layers when possible.
* Builds new layers when instructions or their context have changed.
* `mycustomimage:v2` is a new tag pointing to the newly built image.

While the build runs, carefully watch which instructions show `Using cache` and which ones run again. Instructions before the change may be cached; the modified instruction and those after it are usually rebuilt.

Run the new image:

```bash
docker run mycustomimage:v2
```

Verify that the visible behavior reflects the change you made (for example, additional output or changed behavior).

        Repo:

          GitHub repository: holbertonschool-docker
            Directory: intro_to_containers
            File: docker_build_cache_behavior.csv

      Score of the task

              2.25

            /3

              pts

              75.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Incorrect

                      #### Clasification Codes:

* `CACHE_REUSED` → describes a situation where Docker reuses a previously built layer.
* `CACHE_INVALIDATED` → describes a situation where a layer must be rebuilt because its instruction changed.
* `CASCADE_REBUILD` → describes layers that are rebuilt not because they changed, but because an earlier layer changed.
* `TAG_OPERATION` → describes actions that only change an image’s tag, not its layers.

                        My answers:

                                  A Dockerfile instruction that is identical to the previous build and appears after no modified instructions.

                                  The specific Dockerfile instruction whose text you edited between the first and second build.

                                  An instruction that did not change, but comes after the edited instruction in the Dockerfile.

                                  Assigning a different image name or version using the -t flag during a build while leaving the Dockerfile unchanged.

                                  CACHE_REUSED

                                  CACHE_INVALIDATED

                                  CASCADE_REBUILD

                                  TAG_OPERATION

                          Correct matches:

                                      A Dockerfile instruction that is identical to the previous build and appears after no modified instructions.

                                      The specific Dockerfile instruction whose text you edited between the first and second build.

                                      An instruction that did not change, but comes after the edited instruction in the Dockerfile.

                                      Assigning a different image name or version using the -t flag during a build while leaving the Dockerfile unchanged.

                                      CACHE_REUSED

                                      CACHE_INVALIDATED

                                      CASCADE_REBUILD

                                      TAG_OPERATION

                        Question 2:
                          (1 point)

                          Correct

                        My answers:

                                  A build step where the output includes the phrase Using cache.

                                  A build step where the command is executed again (Running in ...) even though its text did not change, because a previous instruction changed.

                                  A layer whose contents differ because the associated Dockerfile instruction was modified.

                                  A layer that is reused without re-running its associated instruction.

                                  CACHE_REUSED

                                  CASCADE_REBUILD

                                  CACHE_INVALIDATED

                                  CACHE_REUSED

        ×
        Students who are done with "6. Observing Docker Build Cache Behavior"

      7. Understanding the Container Lifecycle

    ### **Introduction**

A container is not just a process running in isolation — it transitions through multiple states such as created, running, stopped, restarted, and removed. Understanding these states is essential for controlling application behavior, debugging, and predicting how changes inside a container persist (or fail to persist).

Containers are inherently **ephemeral**. They start quickly, run a process, and stop when that process exits. Their writable filesystem layer exists only for the life of the container unless external volumes are used. This activity explores that lifecycle and the consequences of container recreation.

---

### **Practical Exploration**

These actions help build intuition about lifecycle transitions and filesystem persistence.
No files must be submitted for this portion.

---

#### **Creating and starting a container**

Run the following:

```
docker run -it --name lifecycle-demo alpine sh
```

**Purpose:**
Creates a new container named `lifecycle-demo` from the `alpine` image and opens an interactive shell.

**Parameters:**

* `-i` → keeps STDIN open
* `-t` → allocates a terminal
* `--name lifecycle-demo` → assigns a reusable container name
* `alpine` → base image
* `sh` → shell run inside the container

Inside the container, create a file:

```
echo "persistent?" > /tmp/testfile.txt
```

Verify it exists:

```
ls /tmp
```

Exit the container:

```
exit
```

---

#### **Stopping and starting again**

Start the same container:

```
docker start lifecycle-demo
```

**Purpose:**
Moves the container from the “stopped” state to the “running” state.

Attach to it:

```
docker exec -it lifecycle-demo sh
```

**Purpose:**
Enters a running container without recreating it.

Check whether `/tmp/testfile.txt` still exists.

Exit again:

```
exit
```

Stop the container:

```
docker stop lifecycle-demo
```

---

#### **Restarting the container**

```
docker restart lifecycle-demo
```

**Purpose:**
Stops and immediately starts the same container.
Check again that the file persists:

```
docker exec -it lifecycle-demo ls /tmp
```

Exit:

```
exit
```

---

#### **Removing and recreating the container**

Remove the container:

```
docker rm lifecycle-demo
```

**Purpose:**
Deletes the container *and its writable layer*.

Create a new container with the same name:

```
docker run -it --name lifecycle-demo alpine sh
```

Check whether `/tmp/testfile.txt` exists.
It should not, the container starts fresh from the image.

Exit:

```
exit
```

      Score of the task

              2.25

            /3

              pts

              75.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

               Retake the quiz

                        Question 1:
                          (1 point)

                          Correct

                      #### Clasification Codes:

* `LIFECYCLE_STATE` → describes a container transition such as start/stop/restart/remove
* `WRITABLE_LAYER` → describes behavior of the container’s temporary filesystem changes
* `REPRODUCIBILITY` → describes how recreating a container restores the original image state
* `PROCESS_MODEL` → describes how a container’s lifecycle depends on the process it runs

                        My answers:

                                  A container begins executing only when its primary process starts.

                                  Stopping the container halts the running process but preserves its writable layer.

                                  Restarting a container destroys the running process and immediately starts a new one using the same filesystem layer.

                                  Removing a container deletes its writable layer along with any temporary filesystem changes.

                                  PROCESS_MODEL

                                  LIFECYCLE_STATE

                                  LIFECYCLE_STATE

                                  WRITABLE_LAYER

                        Question 2:
                          (1 point)

                          Incorrect

                        My answers:

                                  Creating a new container from the same image results in identical initial filesystem contents.

                                  Files created inside /tmp disappear when the container is removed and recreated.

                                  Starting a previously stopped container resumes execution without altering its filesystem state.

                                  Containers created from the same image begin in the same initial configuration regardless of previous runs.

                                  REPRODUCIBILITY

                                  WRITABLE_LAYER

                                  LIFECYCLE_STATE

                                  REPRODUCIBILITY

                          Correct matches:

                                      Creating a new container from the same image results in identical initial filesystem contents.

                                      Files created inside /tmp disappear when the container is removed and recreated.

                                      Starting a previously stopped container resumes execution without altering its filesystem state.

                                      Containers created from the same image begin in the same initial configuration regardless of previous runs.

                                      REPRODUCIBILITY

                                      WRITABLE_LAYER

                                      LIFECYCLE_STATE

                                      REPRODUCIBILITY

        ×
        Students who are done with "7. Understanding the Container Lifecycle"

      8. Volumes and Persistence Basics

    ### **Introduction**

Containers are intentionally ephemeral. Their writable layer disappears when the container is removed, which means data stored inside the container’s filesystem is not preserved by default.
Volumes solve this problem by providing a persistent, host-managed storage mechanism that survives container deletion. Understanding volumes is essential for developing real-world applications such as databases, logs, and user-generated content.

This activity introduces the basics of Docker volumes and how they behave across container lifecycles.

---

### **Practical Exploration**

These actions will help you understand how volumes provide persistence independent of container lifetime.

---

#### **Creating a volume**

Create a named volume using:

```
docker volume create mydata
```

**Purpose:**
Creates a persistent storage location managed by Docker.
`mydata` is the name of the volume, which you will reference later.

You can confirm its existence with:

```
docker volume ls
```

---

#### **Attaching the volume to a container**

Run a container that mounts the volume at `/data`:

```
docker run -it --name volume-demo -v mydata:/data alpine sh
```

**Parameters Explained:**

* `-v mydata:/data`
  Mounts the `mydata` volume to the container’s `/data` directory.
  Any file written in `/data` persists outside the container.

* `alpine`
  The base image.

* `sh`
  Shell process inside the container.

Inside the container, write a file:

```
echo "saved across containers" > /data/example.txt
```

Verify it exists:

```
ls /data
```

Exit:

```
exit
```

---

#### **Destroying the container**

Remove the container:

```
docker rm volume-demo
```

**Purpose:**
Deletes the container *and its writable layer*, but **does not** delete volumes.

Verify the volume still exists:

```
docker volume ls
```

---

#### **Recreating a container with the same volume**

Run a new container using the same volume:

```
docker run -it --name volume-demo2 -v mydata:/data alpine sh
```

Inside the container:

```
ls /data
```

You should see `example.txt`, demonstrating persistence beyond container deletion.

Exit:

```
exit
```

      Score of the task

              3

            /3

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      #### Clasification Codes:

* `EPHEMERAL_LAYER` → describes behavior of the container’s temporary writable layer
* `PERSISTENT_VOLUME` → describes data stored in a volume that survives container deletion
* `MOUNT_OPERATION` → describes the act of connecting a volume to a container
* `ISOLATION_PROPERTY` → describes how volumes and containers maintain separation of data

                        My answers:

                                  Data written here disappears when the container is removed.

                                  Data remains available after the container using it has been deleted.

                                  A directory inside the container is connected to an external storage location.

                                  The container’s writable layer is recreated fresh each time a new container is launched.

                                  EPHEMERAL_LAYER

                                  PERSISTENT_VOLUME

                                  MOUNT_OPERATION

                                  EPHEMERAL_LAYER

                        Question 2:
                          (1 point)

                          Correct

                        My answers:

                                  A volume keeps its content until explicitly removed by the user.

                                  The mount point inside a container shows files that are not part of the image or the container’s writable layer.

                                  Multiple containers can access the same external storage without sharing their internal layers.

                                  The volume-to-container linkage is established by specifying it in the run command.

                                  PERSISTENT_VOLUME

                                  PERSISTENT_VOLUME

                                  ISOLATION_PROPERTY

                                  MOUNT_OPERATION

        ×
        Students who are done with "8. Volumes and Persistence Basics"

      9. Cleaning Up the Docker System State

    ### **Introduction**

Docker accumulates data over time: unused images, stopped containers, orphaned volumes, networks, and various cached layers. Without cleanup, disk usage increases unnecessarily, builds slow down, and outdated artifacts remain on the system.
Learning to manage Docker resources is essential for maintaining a healthy development environment.

This activity introduces practical cleanup commands and requires conceptual classification of what each cleanup operation affects.

---

### **Practical Exploration**

The following actions help you understand how Docker consumes disk space and how cleanup commands affect the system.
No files need to be submitted.

---

#### **Checking current disk usage**

```
docker system df
```

**Purpose:**
Displays how much disk space images, containers, local volumes, and cache layers consume.
This command helps you compare resource usage before and after cleanup.

---

#### **Listing unused containers and images**

List all containers:

```
docker ps -a
```

**Purpose:**
Shows both running and stopped containers.
Stopped containers may be safe to remove.

List all images:

```
docker images
```

**Purpose:**
Displays images stored on the system, including unused ones.

---

#### **Removing unused containers**

```
docker container prune
```

**Purpose:**
Deletes all stopped containers.
Docker will ask for confirmation before removing them.

---

#### **Removing unused images**

```
docker image prune
```

**Purpose:**
Removes dangling images — images not associated with any tag or running container.

To remove **all** unused images (not just dangling ones), use:

```
docker image prune -a
```

**Parameter:**

* `-a` → remove all unused images.

Use this option carefully: it erases images that may be needed later.

---

#### **Removing unused networks**

```
docker network prune
```

**Purpose:**
Deletes networks not used by any container.

---

#### **Removing build cache and unused data**

```
docker builder prune
```

**Purpose:**
Clears cached build layers that are no longer needed.
Useful when Docker builds consume significant space.

---

#### **Removing everything unused**

```
docker system prune
```

**Purpose:**
Combines multiple prune operations to remove unused containers, images, networks, and build cache.

To include unused volumes as well:

```
docker system prune --volumes
```

**Parameter:**

* `--volumes` → removes unused volumes (a more destructive cleanup).

---

#### **Checking disk usage again**

Run:

```
docker system df
```

Compare with your earlier result to confirm that space was reclaimed.

      Score of the task

              3

            /3

              pts

              100.0%

               0 correction requests

             Quiz completed for this task!

               Show solution

                        Question 1:
                          (1 point)

                          Correct

                      #### Clasification Codes:

   * `DISK_REPORT` → describes how Docker reports disk usage
   * `REMOVE_UNUSED` → describes removal of unused artifacts
   * `CACHE_CLEANUP` → refers to removing cached build layers
   * `RESOURCE_SCOPE` → describes which categories of resources a command affects

                        My answers:

                                  Shows the total disk space consumed by images, containers, volumes, and cache.

                                  Deletes stopped containers that no longer serve any purpose.

                                  Removes dangling or unused images that occupy disk space.

                                  Clears build layers created during previous image builds.

                                  DISK_REPORT

                                  REMOVE_UNUSED

                                  REMOVE_UNUSED

                                  CACHE_CLEANUP

                        Question 2:
                          (1 point)

                          Correct

                        My answers:

                                  Describes that docker system prune removes multiple types of unused resources at once.

                                  Indicates that disk usage decreases only after unused objects are pruned.

                                  Identifies unused networks that can safely be deleted.

                                  Describes that pruning with the --volumes flag extends cleanup to persistent storage.

                                  RESOURCE_SCOPE

                                  DISK_REPORT

                                  REMOVE_UNUSED

                                  RESOURCE_SCOPE

        ×
        Students who are done with "9. Cleaning Up the Docker System State"

            Tasks list

                  0

                  1

                  2

                  3

                  4

                  5

                  6

                  7

                  8

                  9

            Task 4 of 9

                       Previous project

                          Next project

                         Previous project

                            Next project

          Tasks list

              0. Computing Environment

                  0.6/1

              1. Identifying Development Challenges

                  0.8/1

              2. Preparing the Local Environment

                  1/1

              3. Pulling and Running a Basic Container

                  1/1

              4. Inspecting Images and Containers

                  2.25/3

              5. Creating a Custom Dockerfile

                  2.25/3

              6. Observing Docker Build Cache Behavior

                  2.25/3

              7. Understanding the Container Lifecycle

                  2.25/3

              8. Volumes and Persistence Basics

                  3/3

              9. Cleaning Up the Docker System State

                  3/3