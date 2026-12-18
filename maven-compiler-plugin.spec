Name:		maven-compiler-plugin
Version:	3.16.0
Release:	1
Summary:	Compiles the sources of a Maven project
Group:		Development/Java
License:	Apache-2.0
URL:		https://maven.apache.org/plugins/maven-compiler-plugin/
Source0:	https://github.com/apache/maven-compiler-plugin/archive/refs/tags/maven-compiler-plugin-%{version}.tar.gz#/maven-compiler-plugin-%{version}.tar.gz
# The tag has no license file. This copy is in git, so the build does not
# download it.
Source1:	LICENSE-2.0.txt
BuildArch:	noarch
BuildRequires:	python
BuildRequires:	maven
BuildRequires:	maven-components >= 3.10.0
BuildRequires:	java-current-devel
# Generates META-INF/maven/plugin.xml. The separate annotations package
# conflicts with maven-components on the same index file.
BuildRequires:	maven-plugin-tools
BuildRequires:	mvn(org.apache.maven.plugins:maven-plugin-plugin)
# The descriptor goal still loads XMLWriter from the old plexus-utils package.
BuildRequires:	mvn(org.codehaus.plexus:plexus-xml)
BuildRequires:	plexus-xml
BuildRequires:	mvn(org.codehaus.plexus:plexus-compiler-api)
BuildRequires:	mvn(org.codehaus.plexus:plexus-compiler-manager)
BuildRequires:	mvn(org.codehaus.plexus:plexus-compiler-javac)
BuildRequires:	plexus-compiler >= 2.18.0
Requires:	plexus-compiler >= 2.18.0
BuildRequires:	mvn(org.codehaus.plexus:plexus-java)
BuildRequires:	plexus-java >= 1.7.0
Requires:	plexus-java >= 1.7.0
BuildRequires:	mvn(org.apache.maven.shared:maven-shared-utils)
BuildRequires:	maven-shared-utils >= 3.5.0
Requires:	maven-shared-utils >= 3.5.0
BuildRequires:	mvn(org.apache.maven.shared:maven-shared-incremental)
BuildRequires:	maven-shared-incremental >= 1.1-5.3
Requires:	maven-shared-incremental >= 1.1-5.3
BuildRequires:	mvn(commons-io:commons-io)
BuildRequires:	apache-commons-io >= 1:2.22.0
Requires:	apache-commons-io >= 1:2.22.0
BuildRequires:	mvn(org.codehaus.plexus:plexus-utils)
BuildRequires:	plexus-utils >= 3.6.2
Requires:	plexus-utils >= 3.6.2
BuildRequires:	mvn(org.ow2.asm:asm)
BuildRequires:	objectweb-asm >= 9.11.1
Requires:	objectweb-asm >= 9.11.1
BuildRequires:	mvn(javax.inject:javax.inject)
# javax.inject and jakarta-inject both provide this coordinate.
BuildRequires:	javax.inject >= 1-2
Requires:	javax.inject >= 1-2
BuildRequires:	mvn(org.apache.maven:maven-plugin-api)
BuildRequires:	mvn(org.apache.maven:maven-core)
BuildRequires:	mvn(org.apache.maven:maven-artifact)
BuildRequires:	mvn(org.apache.maven:maven-model)
BuildRequires:	mvn(org.apache.maven.resolver:maven-resolver-api)
BuildRequires:	mvn(org.apache.maven.resolver:maven-resolver-util)
BuildRequires:	mvn(org.apache.maven.plugin-tools:maven-plugin-annotations)
BuildSystem:	maven
BuildOption(install):	--file-name %{name}

Obsoletes:	maven2-plugin-compiler <= 0:2.0.8
Provides:	maven2-plugin-compiler = %{EVRD}
Obsoletes:	maven-compiler-plugin-javadoc < %{EVRD}

%description
Compiles main and test sources. 3.16 is the last stable release.
4.0.0 is still a beta. The default compiler is plexus-compiler-javac
2.18, which accepts a 1.8 release version. Tests need JUnit Jupiter,
so they are not run.

%prep
%autosetup -n maven-compiler-plugin-maven-compiler-plugin-%{version}
rm -rf src/test src/it .github
cp -p %{SOURCE1} LICENSE
python - <<'PY'
import xml.etree.ElementTree as ET
NS = "http://maven.apache.org/POM/4.0.0"
ET.register_namespace("", NS)

def tag(name):
    return "{" + NS + "}" + name

def add(parent, name, text):
    node = ET.SubElement(parent, tag(name))
    node.text = text
    return node

root = ET.Element(tag("project"))
add(root, "modelVersion", "4.0.0")
add(root, "groupId", "org.apache.maven.plugins")
add(root, "artifactId", "maven-compiler-plugin")
add(root, "version", "%{version}")
add(root, "packaging", "maven-plugin")
add(root, "name", "Apache Maven Compiler Plugin")
props = ET.SubElement(root, tag("properties"))
add(props, "maven.compiler.release", "8")
add(props, "project.build.sourceEncoding", "UTF-8")
deps = ET.SubElement(root, tag("dependencies"))
items = (
    ("org.codehaus.plexus", "plexus-compiler-api", "2.18.0", None),
    ("org.codehaus.plexus", "plexus-compiler-manager", "2.18.0", None),
    ("org.codehaus.plexus", "plexus-compiler-javac", "2.18.0", "runtime"),
    ("org.codehaus.plexus", "plexus-java", "1.7.0", None),
    ("org.apache.maven.shared", "maven-shared-utils", "3.5.0", None),
    ("org.apache.maven.shared", "maven-shared-incremental", "1.1", None),
    ("commons-io", "commons-io", "2.22.0", None),
    ("org.codehaus.plexus", "plexus-utils", "3.6.2", None),
    ("org.ow2.asm", "asm", "9.11.1", None),
    ("javax.inject", "javax.inject", "1", None),
    ("org.apache.maven", "maven-plugin-api", "3.10.0", "provided"),
    ("org.apache.maven", "maven-core", "3.10.0", "provided"),
    ("org.apache.maven", "maven-artifact", "3.10.0", "provided"),
    ("org.apache.maven", "maven-model", "3.10.0", "provided"),
    ("org.apache.maven.resolver", "maven-resolver-api", "2.0.24", "provided"),
    ("org.apache.maven.resolver", "maven-resolver-util", "2.0.24", "provided"),
    ("org.apache.maven.plugin-tools", "maven-plugin-annotations", "3.15.2", "provided"),
)
for group, artifact, version, scope in items:
    dep = ET.SubElement(deps, tag("dependency"))
    add(dep, "groupId", group)
    add(dep, "artifactId", artifact)
    add(dep, "version", version)
    if scope:
        add(dep, "scope", scope)
build = ET.SubElement(root, tag("build"))
plugins = ET.SubElement(build, tag("plugins"))
plugin = ET.SubElement(plugins, tag("plugin"))
add(plugin, "groupId", "org.apache.maven.plugins")
add(plugin, "artifactId", "maven-plugin-plugin")
# The lifecycle binding asks for 3.15.1. The packaged plugin is 3.16.0.
add(plugin, "version", "3.16.0")
# plexus-utils 4 no longer contains XMLWriter. The descriptor writer
# still needs that class, and the 3.5.1 request is only a stub.
pdeps = ET.SubElement(plugin, tag("dependencies"))
pdep = ET.SubElement(pdeps, tag("dependency"))
add(pdep, "groupId", "org.codehaus.plexus")
add(pdep, "artifactId", "plexus-xml")
add(pdep, "version", "4.0.0")
ET.ElementTree(root).write("pom.xml", encoding="utf-8", xml_declaration=True)
PY

%files -f .mfiles
%doc LICENSE README.md
