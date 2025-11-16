// 3D Background Animation with Three.js
class BackgroundAnimation {
  constructor() {
    this.container = document.createElement('canvas');
    this.container.id = 'bg-canvas';
    document.body.insertBefore(this.container, document.body.firstChild);
    
    this.setupThree();
    this.createParticles();
    this.animate();
    window.addEventListener('resize', () => this.onWindowResize(), false);
  }

  setupThree() {
    // Scene
    this.scene = new THREE.Scene();
    
    // Camera
    this.camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
    this.camera.position.z = 30;
    
    // Renderer
    this.renderer = new THREE.WebGLRenderer({
      canvas: this.container,
      alpha: true,
      antialias: true
    });
    this.renderer.setPixelRatio(window.devicePixelRatio);
    this.renderer.setSize(window.innerWidth, window.innerHeight);
    
    // Mouse position for interaction
    this.mouseX = 0;
    this.mouseY = 0;
    document.addEventListener('mousemove', (event) => {
      this.mouseX = (event.clientX - window.innerWidth / 2) * 0.01;
      this.mouseY = (event.clientY - window.innerHeight / 2) * 0.01;
    });
  }

  createParticles() {
    // Create particles
    const particles = 100;
    const geometry = new THREE.BufferGeometry();
    const positions = [];
    const colors = [];
    const color = new THREE.Color();
    
    // Color palette
    const colorPalette = [
      0x00ffff, // Cyan
      0x00b4d8, // Sky blue
      0x0077b6, // Deep blue
      0x90e0ef, // Light blue
      0x48cae4  // Azure
    ];
    
    for (let i = 0; i < particles; i++) {
      // Position
      const x = (Math.random() - 0.5) * 2000;
      const y = (Math.random() - 0.5) * 2000;
      const z = (Math.random() - 0.5) * 2000;
      positions.push(x, y, z);
      
      // Color
      const col = colorPalette[Math.floor(Math.random() * colorPalette.length)];
      color.setHex(col);
      colors.push(color.r, color.g, color.b);
    }
    
    geometry.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3));
    geometry.setAttribute('color', new THREE.Float32BufferAttribute(colors, 3));
    
    // Material
    const material = new THREE.PointsMaterial({
      size: 2,
      vertexColors: true,
      transparent: true,
      opacity: 0.8,
      blending: THREE.AdditiveBlending
    });
    
    // Points
    this.particles = new THREE.Points(geometry, material);
    this.scene.add(this.particles);
    
    // Create connections
    this.createConnections(geometry);
  }

  createConnections(geometry) {
    // Create lines between nearby particles
    const lineMaterial = new THREE.LineBasicMaterial({
      color: 0x4cc9f0,
      transparent: true,
      opacity: 0.2,
      blending: THREE.AdditiveBlending
    });
    
    const positions = geometry.attributes.position.array;
    this.lines = [];
    
    for (let i = 0; i < positions.length; i += 3) {
      if (Math.random() > 0.9) { // Only connect some particles
        for (let j = i + 3; j < positions.length; j += 3) {
          if (Math.random() > 0.95) { // Random chance to connect
            const dx = positions[i] - positions[j];
            const dy = positions[i + 1] - positions[j + 1];
            const dz = positions[i + 2] - positions[j + 2];
            const distance = Math.sqrt(dx * dx + dy * dy + dz * dz);
            
            if (distance < 300) { // Only connect nearby particles
              const lineGeometry = new THREE.BufferGeometry().setFromPoints([
                new THREE.Vector3(positions[i], positions[i + 1], positions[i + 2]),
                new THREE.Vector3(positions[j], positions[j + 1], positions[j + 2])
              ]);
              
              const line = new THREE.Line(lineGeometry, lineMaterial);
              this.scene.add(line);
              this.lines.push({
                line: line,
                v1: new THREE.Vector3(positions[i], positions[i + 1], positions[i + 2]),
                v2: new THREE.Vector3(positions[j], positions[j + 1], positions[j + 2]),
                speed: 0.2 + Math.random() * 0.3
              });
            }
          }
        }
      }
    }
  }

  onWindowResize() {
    this.camera.aspect = window.innerWidth / window.innerHeight;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(window.innerWidth, window.innerHeight);
  }

  animate() {
    requestAnimationFrame(() => this.animate());
    this.render();
  }

  render() {
    // Rotate particles
    if (this.particles) {
      this.particles.rotation.x += 0.0001;
      this.particles.rotation.y += 0.0002;
      
      // Slight camera movement based on mouse
      this.camera.position.x += (this.mouseX - this.camera.position.x) * 0.01;
      this.camera.position.y += (-this.mouseY - this.camera.position.y) * 0.01;
      this.camera.lookAt(this.scene.position);
      
      // Animate lines
      const time = Date.now() * 0.001;
      this.lines.forEach((lineObj, i) => {
        const { line, v1, v2, speed } = lineObj;
        const t = (Math.sin(time * speed) + 1) * 0.5;
        
        // Create a smooth curve between points
        const curve = new THREE.QuadraticBezierCurve3(
          v1,
          new THREE.Vector3(
            (v1.x + v2.x) / 2 + (Math.sin(time * speed) * 10),
            (v1.y + v2.y) / 2 + (Math.cos(time * speed) * 10),
            (v1.z + v2.z) / 2 + (Math.sin(time * speed) * 5)
          ),
          v2
        );
        
        const points = curve.getPoints(10);
        line.geometry.setFromPoints(points);
      });
    }
    
    this.renderer.render(this.scene, this.camera);
  }
}

// Initialize the background when the page loads
window.addEventListener('load', () => {
  new BackgroundAnimation();
});
